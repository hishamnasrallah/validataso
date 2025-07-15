#!/usr/bin/env python3
"""
Test Report Generator
Aggregates test results from all test types and generates a comprehensive report
"""

import os
import json
import xml.etree.ElementTree as ET
from datetime import datetime
from typing import Dict, List, Any
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from jinja2 import Template

class TestReportGenerator:
    def __init__(self, results_dir="/results", report_dir="/app/report"):
        self.results_dir = Path(results_dir)
        self.report_dir = Path(report_dir)
        self.report_dir.mkdir(exist_ok=True)
        
        self.test_results = {
            "unit": {"passed": 0, "failed": 0, "skipped": 0, "errors": 0, "time": 0},
            "property": {"passed": 0, "failed": 0, "skipped": 0, "errors": 0, "time": 0},
            "integration": {"passed": 0, "failed": 0, "skipped": 0, "errors": 0, "time": 0},
            "e2e": {"passed": 0, "failed": 0, "skipped": 0, "errors": 0, "time": 0}
        }
        
        self.failed_tests = []
        self.coverage_data = {}
    
    def parse_junit_xml(self, xml_file: Path, test_type: str):
        """Parse JUnit XML test results"""
        try:
            tree = ET.parse(xml_file)
            root = tree.getroot()
            
            # Handle both testsuite and testsuites root elements
            if root.tag == "testsuites":
                testsuites = root.findall("testsuite")
            else:
                testsuites = [root]
            
            for testsuite in testsuites:
                tests = int(testsuite.get("tests", 0))
                failures = int(testsuite.get("failures", 0))
                errors = int(testsuite.get("errors", 0))
                skipped = int(testsuite.get("skipped", 0))
                time = float(testsuite.get("time", 0))
                
                passed = tests - failures - errors - skipped
                
                self.test_results[test_type]["passed"] += passed
                self.test_results[test_type]["failed"] += failures
                self.test_results[test_type]["errors"] += errors
                self.test_results[test_type]["skipped"] += skipped
                self.test_results[test_type]["time"] += time
                
                # Collect failed test details
                for testcase in testsuite.findall(".//testcase"):
                    failure = testcase.find("failure")
                    error = testcase.find("error")
                    
                    if failure is not None or error is not None:
                        self.failed_tests.append({
                            "type": test_type,
                            "suite": testsuite.get("name", "Unknown"),
                            "test": f"{testcase.get('classname', '')}.{testcase.get('name', '')}",
                            "message": (failure or error).get("message", "No message"),
                            "details": (failure or error).text or "No details"
                        })
        
        except Exception as e:
            print(f"Error parsing {xml_file}: {e}")
    
    def parse_coverage_xml(self, xml_file: Path):
        """Parse coverage XML results"""
        try:
            tree = ET.parse(xml_file)
            root = tree.getroot()
            
            self.coverage_data = {
                "line_rate": float(root.get("line-rate", 0)) * 100,
                "branch_rate": float(root.get("branch-rate", 0)) * 100,
                "lines_covered": int(root.get("lines-covered", 0)),
                "lines_valid": int(root.get("lines-valid", 0))
            }
        except Exception as e:
            print(f"Error parsing coverage XML: {e}")
    
    def collect_results(self):
        """Collect all test results from result directories"""
        for test_type in ["unit", "property", "integration", "e2e"]:
            result_dir = self.results_dir / test_type
            if result_dir.exists():
                # Look for JUnit XML files
                for xml_file in result_dir.glob("*-results.xml"):
                    self.parse_junit_xml(xml_file, test_type)
                
                # Look for coverage files
                coverage_file = result_dir / f"{test_type}-coverage.xml"
                if coverage_file.exists() and test_type == "unit":
                    self.parse_coverage_xml(coverage_file)
    
    def generate_charts(self):
        """Generate visualization charts"""
        # Test results pie chart
        plt.figure(figsize=(10, 6))
        
        # Calculate totals
        total_passed = sum(r["passed"] for r in self.test_results.values())
        total_failed = sum(r["failed"] for r in self.test_results.values())
        total_errors = sum(r["errors"] for r in self.test_results.values())
        total_skipped = sum(r["skipped"] for r in self.test_results.values())
        
        # Pie chart
        plt.subplot(1, 2, 1)
        sizes = [total_passed, total_failed, total_errors, total_skipped]
        labels = ["Passed", "Failed", "Errors", "Skipped"]
        colors = ["#28a745", "#dc3545", "#ffc107", "#6c757d"]
        
        plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
        plt.title("Overall Test Results")
        
        # Bar chart by test type
        plt.subplot(1, 2, 2)
        test_types = list(self.test_results.keys())
        passed = [self.test_results[t]["passed"] for t in test_types]
        failed = [self.test_results[t]["failed"] + self.test_results[t]["errors"] for t in test_types]
        
        x = range(len(test_types))
        width = 0.35
        
        plt.bar([i - width/2 for i in x], passed, width, label='Passed', color='#28a745')
        plt.bar([i + width/2 for i in x], failed, width, label='Failed', color='#dc3545')
        
        plt.xlabel('Test Type')
        plt.ylabel('Number of Tests')
        plt.title('Test Results by Type')
        plt.xticks(x, test_types)
        plt.legend()
        
        plt.tight_layout()
        plt.savefig(self.report_dir / "test_results_chart.png")
        plt.close()
        
        # Coverage chart if available
        if self.coverage_data:
            plt.figure(figsize=(8, 6))
            coverage_types = ["Line Coverage", "Branch Coverage"]
            coverage_values = [
                self.coverage_data["line_rate"],
                self.coverage_data["branch_rate"]
            ]
            
            plt.bar(coverage_types, coverage_values, color=['#17a2b8', '#20c997'])
            plt.ylim(0, 100)
            plt.ylabel('Coverage %')
            plt.title('Code Coverage Report')
            
            for i, v in enumerate(coverage_values):
                plt.text(i, v + 1, f'{v:.1f}%', ha='center')
            
            plt.savefig(self.report_dir / "coverage_chart.png")
            plt.close()
    
    def generate_html_report(self):
        """Generate HTML report"""
        template = Template("""
<!DOCTYPE html>
<html>
<head>
    <title>Test Report - {{ timestamp }}</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        h1, h2 { color: #333; }
        .summary { background: #f8f9fa; padding: 20px; border-radius: 5px; margin: 20px 0; }
        .passed { color: #28a745; font-weight: bold; }
        .failed { color: #dc3545; font-weight: bold; }
        .skipped { color: #6c757d; }
        table { border-collapse: collapse; width: 100%; margin: 20px 0; }
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
        th { background-color: #f2f2f2; }
        .chart { margin: 20px 0; text-align: center; }
        .failed-test { background-color: #f8d7da; margin: 10px 0; padding: 10px; border-radius: 5px; }
        .test-type { display: inline-block; padding: 2px 8px; border-radius: 3px; font-size: 12px; }
        .unit { background-color: #d1ecf1; }
        .property { background-color: #d4edda; }
        .integration { background-color: #fff3cd; }
        .e2e { background-color: #f8d7da; }
    </style>
</head>
<body>
    <h1>Test Execution Report</h1>
    <p>Generated: {{ timestamp }}</p>
    
    <div class="summary">
        <h2>Summary</h2>
        <p>Total Tests: {{ total_tests }}</p>
        <p class="passed">Passed: {{ total_passed }}</p>
        <p class="failed">Failed: {{ total_failed }}</p>
        <p class="failed">Errors: {{ total_errors }}</p>
        <p class="skipped">Skipped: {{ total_skipped }}</p>
        <p>Total Time: {{ total_time }}s</p>
        {% if coverage_data %}
        <p>Line Coverage: {{ coverage_data.line_rate }}%</p>
        <p>Branch Coverage: {{ coverage_data.branch_rate }}%</p>
        {% endif %}
    </div>
    
    <h2>Results by Test Type</h2>
    <table>
        <tr>
            <th>Type</th>
            <th>Passed</th>
            <th>Failed</th>
            <th>Errors</th>
            <th>Skipped</th>
            <th>Time (s)</th>
        </tr>
        {% for test_type, results in test_results.items() %}
        <tr>
            <td><span class="test-type {{ test_type }}">{{ test_type }}</span></td>
            <td class="passed">{{ results.passed }}</td>
            <td class="failed">{{ results.failed }}</td>
            <td class="failed">{{ results.errors }}</td>
            <td class="skipped">{{ results.skipped }}</td>
            <td>{{ "%.2f"|format(results.time) }}</td>
        </tr>
        {% endfor %}
    </table>
    
    <div class="chart">
        <h2>Test Results Visualization</h2>
        <img src="test_results_chart.png" alt="Test Results Chart">
    </div>
    
    {% if coverage_data %}
    <div class="chart">
        <h2>Code Coverage</h2>
        <img src="coverage_chart.png" alt="Coverage Chart">
    </div>
    {% endif %}
    
    {% if failed_tests %}
    <h2>Failed Tests</h2>
    {% for test in failed_tests %}
    <div class="failed-test">
        <h3>{{ test.test }}</h3>
        <p><span class="test-type {{ test.type }}">{{ test.type }}</span> - {{ test.suite }}</p>
        <p><strong>{{ test.message }}</strong></p>
        <pre>{{ test.details[:500] }}{% if test.details|length > 500 %}...{% endif %}</pre>
    </div>
    {% endfor %}
    {% endif %}
</body>
</html>
        """)
        
        # Calculate totals
        total_passed = sum(r["passed"] for r in self.test_results.values())
        total_failed = sum(r["failed"] for r in self.test_results.values())
        total_errors = sum(r["errors"] for r in self.test_results.values())
        total_skipped = sum(r["skipped"] for r in self.test_results.values())
        total_tests = total_passed + total_failed + total_errors + total_skipped
        total_time = sum(r["time"] for r in self.test_results.values())
        
        html_content = template.render(
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            test_results=self.test_results,
            total_tests=total_tests,
            total_passed=total_passed,
            total_failed=total_failed,
            total_errors=total_errors,
            total_skipped=total_skipped,
            total_time=round(total_time, 2),
            coverage_data=self.coverage_data if self.coverage_data else None,
            failed_tests=self.failed_tests[:10]  # Show first 10 failed tests
        )
        
        with open(self.report_dir / "index.html", "w") as f:
            f.write(html_content)
    
    def generate_summary(self):
        """Generate text summary"""
        total_passed = sum(r["passed"] for r in self.test_results.values())
        total_failed = sum(r["failed"] for r in self.test_results.values())
        total_errors = sum(r["errors"] for r in self.test_results.values())
        total_skipped = sum(r["skipped"] for r in self.test_results.values())
        total_tests = total_passed + total_failed + total_errors + total_skipped
        
        summary = f"""
TEST EXECUTION SUMMARY
=====================
Total Tests: {total_tests}
Passed: {total_passed}
Failed: {total_failed}
Errors: {total_errors}
Skipped: {total_skipped}

Results by Type:
"""
        
        for test_type, results in self.test_results.items():
            summary += f"\n{test_type.upper()}:"
            summary += f"\n  Passed: {results['passed']}"
            summary += f"\n  Failed: {results['failed']}"
            summary += f"\n  Errors: {results['errors']}"
            summary += f"\n  Time: {results['time']:.2f}s"
        
        if self.coverage_data:
            summary += f"\n\nCODE COVERAGE:"
            summary += f"\n  Line Coverage: {self.coverage_data['line_rate']:.1f}%"
            summary += f"\n  Branch Coverage: {self.coverage_data['branch_rate']:.1f}%"
        
        if total_failed + total_errors > 0:
            summary += f"\n\nSTATUS: FAILED ❌"
        else:
            summary += f"\n\nSTATUS: PASSED ✅"
        
        with open(self.report_dir / "summary.txt", "w") as f:
            f.write(summary)
        
        print(summary)
    
    def run(self):
        """Run the report generation"""
        print("Collecting test results...")
        self.collect_results()
        
        print("Generating charts...")
        self.generate_charts()
        
        print("Generating HTML report...")
        self.generate_html_report()
        
        print("Generating summary...")
        self.generate_summary()
        
        print(f"Report generated in {self.report_dir}")

if __name__ == "__main__":
    generator = TestReportGenerator()
    generator.run() 