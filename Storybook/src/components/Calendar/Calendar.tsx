import React, { useState, useMemo } from 'react';
import { ChevronLeftIcon } from '@/icons/ChevronLeftIcon';
import { ChevronRightIcon } from '@/icons/ChevronRightIcon';

export interface CalendarProps {
  startDate?: Date;
  endDate?: Date;
  onDateRangeChange?: (startDate: Date | null, endDate: Date | null) => void;
  onApply?: (startDate: Date | null, endDate: Date | null) => void;
  onClear?: () => void;
  className?: string;
}

interface QuickFilter {
  label: string;
  value: string;
  getDateRange: () => { start: Date | null; end: Date | null };
}

const QUICK_FILTERS: QuickFilter[] = [
  {
    label: 'All time',
    value: 'all-time',
    getDateRange: () => ({ start: null, end: null }),
  },
  {
    label: 'Today',
    value: 'today',
    getDateRange: () => {
      const today = new Date();
      return { start: today, end: today };
    },
  },
  {
    label: 'Last week',
    value: 'last-week',
    getDateRange: () => {
      const today = new Date();
      const lastWeek = new Date(today);
      lastWeek.setDate(today.getDate() - 7);
      return { start: lastWeek, end: today };
    },
  },
  {
    label: 'Last month',
    value: 'last-month',
    getDateRange: () => {
      const today = new Date();
      const lastMonth = new Date(today);
      lastMonth.setMonth(today.getMonth() - 1);
      return { start: lastMonth, end: today };
    },
  },
  {
    label: 'Last year',
    value: 'last-year',
    getDateRange: () => {
      const today = new Date();
      const lastYear = new Date(today);
      lastYear.setFullYear(today.getFullYear() - 1);
      return { start: lastYear, end: today };
    },
  },
];

const MONTHS = [
  'January', 'February', 'March', 'April', 'May', 'June',
  'July', 'August', 'September', 'October', 'November', 'December'
];

const DAYS = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];

export const Calendar: React.FC<CalendarProps> = ({
  startDate,
  endDate,
  onDateRangeChange,
  onApply,
  onClear,
  className = '',
}) => {
  const [currentDate, setCurrentDate] = useState(new Date());
  const [selectedStartDate, setSelectedStartDate] = useState<Date | null>(startDate || null);
  const [selectedEndDate, setSelectedEndDate] = useState<Date | null>(endDate || null);
  const [selectedFilter, setSelectedFilter] = useState<string>('all-time');
  const [isSelectingEnd, setIsSelectingEnd] = useState(false);

  const currentMonth = currentDate.getMonth();
  const currentYear = currentDate.getFullYear();
  
  const nextMonth = currentMonth === 11 ? 0 : currentMonth + 1;
  const nextYear = currentMonth === 11 ? currentYear + 1 : currentYear;

  const navigateMonth = (direction: 'prev' | 'next') => {
    const newDate = new Date(currentDate);
    if (direction === 'prev') {
      newDate.setMonth(currentMonth - 1);
    } else {
      newDate.setMonth(currentMonth + 1);
    }
    setCurrentDate(newDate);
  };

  const generateCalendarDays = (month: number, year: number) => {
    const firstDay = new Date(year, month, 1);
    const lastDay = new Date(year, month + 1, 0);
    const startDate = new Date(firstDay);
    startDate.setDate(startDate.getDate() - firstDay.getDay());

    const days = [];
    const current = new Date(startDate);

    for (let i = 0; i < 42; i++) {
      days.push(new Date(current));
      current.setDate(current.getDate() + 1);
    }

    return { days, firstDay, lastDay };
  };

  const isDateInCurrentMonth = (date: Date, month: number) => {
    return date.getMonth() === month;
  };

  const isDateSelected = (date: Date) => {
    if (!selectedStartDate && !selectedEndDate) return false;
    
    const dateTime = date.getTime();
    const startTime = selectedStartDate?.getTime();
    const endTime = selectedEndDate?.getTime();

    if (startTime && endTime) {
      return dateTime >= startTime && dateTime <= endTime;
    }
    
    return dateTime === startTime || dateTime === endTime;
  };

  const isDateInRange = (date: Date) => {
    if (!selectedStartDate || !selectedEndDate) return false;
    const dateTime = date.getTime();
    const startTime = selectedStartDate.getTime();
    const endTime = selectedEndDate.getTime();
    return dateTime > startTime && dateTime < endTime;
  };

  const handleDateClick = (date: Date) => {
    if (!selectedStartDate || (selectedStartDate && selectedEndDate)) {
      setSelectedStartDate(date);
      setSelectedEndDate(null);
      setIsSelectingEnd(true);
      setSelectedFilter('');
    } else if (selectedStartDate && !selectedEndDate) {
      if (date.getTime() < selectedStartDate.getTime()) {
        setSelectedStartDate(date);
        setSelectedEndDate(selectedStartDate);
      } else {
        setSelectedEndDate(date);
      }
      setIsSelectingEnd(false);
    }
    
    onDateRangeChange?.(selectedStartDate, selectedEndDate);
  };

  const handleQuickFilterClick = (filter: QuickFilter) => {
    const { start, end } = filter.getDateRange();
    setSelectedStartDate(start);
    setSelectedEndDate(end);
    setSelectedFilter(filter.value);
    onDateRangeChange?.(start, end);
  };

  const handleClear = () => {
    setSelectedStartDate(null);
    setSelectedEndDate(null);
    setSelectedFilter('');
    onClear?.();
  };

  const handleApply = () => {
    onApply?.(selectedStartDate, selectedEndDate);
  };

  const formatDate = (date: Date | null) => {
    if (!date) return '';
    return `${date.getDate().toString().padStart(2, '0')} / ${(date.getMonth() + 1).toString().padStart(2, '0')} / ${date.getFullYear()}`;
  };

  const renderCalendarMonth = (month: number, year: number) => {
    const { days } = generateCalendarDays(month, year);

    return (
      <div className="flex-1">
        <div className="text-center font-medium text-gray-900 mb-4">
          {MONTHS[month]} {year}
        </div>
        
        <div className="grid grid-cols-7 gap-1 mb-2">
          {DAYS.map(day => (
            <div key={day} className="text-center text-sm text-gray-500 py-2">
              {day}
            </div>
          ))}
        </div>
        
        <div className="grid grid-cols-7 gap-1">
          {days.map((date, index) => {
            const isCurrentMonth = isDateInCurrentMonth(date, month);
            const isSelected = isDateSelected(date);
            const isInRange = isDateInRange(date);
            const isToday = date.toDateString() === new Date().toDateString();

            return (
              <button
                key={index}
                onClick={() => isCurrentMonth && handleDateClick(date)}
                disabled={!isCurrentMonth}
                className={`
                  w-8 h-8 rounded-lg text-sm font-medium transition-colors
                  ${isCurrentMonth ? 'hover:bg-gray-100' : 'text-gray-300 cursor-not-allowed'}
                  ${isSelected ? 'bg-blue-600 text-white hover:bg-blue-700' : ''}
                  ${isInRange ? 'bg-blue-100 text-blue-600' : ''}
                  ${isToday && !isSelected ? 'bg-gray-900 text-white' : ''}
                  ${!isCurrentMonth && !isSelected && !isInRange ? 'text-gray-300' : ''}
                `}
              >
                {date.getDate()}
              </button>
            );
          })}
        </div>
      </div>
    );
  };

  return (
    <div className={`bg-white rounded-2xl shadow-lg border border-gray-200 p-6 w-full max-w-4xl ${className}`}>
      <div className="flex gap-6">
        <div className="w-32 flex-shrink-0">
          <div className="space-y-1">
            {QUICK_FILTERS.map((filter) => (
              <button
                key={filter.value}
                onClick={() => handleQuickFilterClick(filter)}
                className={`
                  w-full text-left px-3 py-2 rounded-lg text-sm font-medium transition-colors
                  ${selectedFilter === filter.value 
                    ? 'bg-blue-600 text-white' 
                    : 'text-gray-700 hover:bg-gray-100'
                  }
                `}
              >
                {filter.label}
                {selectedFilter === filter.value && (
                  <span className="ml-2 w-2 h-2 bg-white rounded-full inline-block"></span>
                )}
              </button>
            ))}
          </div>
        </div>

        <div className="flex-1">
          <div className="flex items-center justify-between mb-6">
            <button
              onClick={() => navigateMonth('prev')}
              className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
            >
              <ChevronLeftIcon color="#6B7280" />
            </button>
            
            <button
              onClick={() => navigateMonth('next')}
              className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
            >
              <ChevronRightIcon color="#6B7280" />
            </button>
          </div>

          <div className="flex gap-8">
            {renderCalendarMonth(currentMonth, currentYear)}
            {renderCalendarMonth(nextMonth, nextYear)}
          </div>

          <div className="flex items-center justify-between mt-6 pt-6 border-t border-gray-200">
            <div className="flex items-center gap-4">
              <div className="flex items-center gap-2">
                <span className="text-sm text-gray-600">Start</span>
                <span className="text-sm font-medium text-gray-900">
                  {formatDate(selectedStartDate)}
                </span>
              </div>
              <div className="flex items-center gap-2">
                <span className="text-sm text-gray-600">End</span>
                <span className="text-sm font-medium text-gray-900">
                  {formatDate(selectedEndDate)}
                </span>
              </div>
            </div>

            <div className="flex gap-3">
              <button
                onClick={handleClear}
                className="px-4 py-2 text-sm font-medium text-gray-700 hover:bg-gray-100 rounded-lg transition-colors"
              >
                Clear
              </button>
              <button
                onClick={handleApply}
                className="px-6 py-2 text-sm font-medium bg-gray-900 text-white rounded-lg hover:bg-gray-800 transition-colors"
              >
                Apply
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
