import React from "react";
import { Calendar } from "./Calendar";
import { Meta, StoryObj } from "@storybook/react";

const meta: Meta<typeof Calendar> = {
  title: "Components/Calendar",
  component: Calendar,
  tags: ["autodocs"],
  parameters: {
    layout: "centered",
  },
  argTypes: { 
    startDate: {
      control: 'date',
      description: 'Initial start date for the calendar'
    },
    endDate: {
      control: 'date', 
      description: 'Initial end date for the calendar'
    },
    onDateRangeChange: {
      action: 'dateRangeChanged',
      description: 'Callback fired when date range changes'
    },
    onApply: {
      action: 'applied',
      description: 'Callback fired when Apply button is clicked'
    },
    onClear: {
      action: 'cleared',
      description: 'Callback fired when Clear button is clicked'
    },
    className: {
      control: 'text',
      description: 'Additional CSS classes'
    }
  },
  render: (args) => {
    const { startDate, endDate, ...restArgs } = args;
    
    const startDateObj = startDate ? new Date(startDate) : undefined;
    const endDateObj = endDate ? new Date(endDate) : undefined;
    
    return React.createElement(Calendar, {
      ...restArgs,
      startDate: startDateObj,
      endDate: endDateObj,
    });
  },
};

export default meta;
type Story = StoryObj<typeof Calendar>;

export const Playground: Story = {
  args: {
    startDate: undefined,
    endDate: undefined,
    className: '',
  },
  parameters: {
    docs: {
      description: {
        story: 'Interactive calendar component with date range selection and quick filters. Click on dates to select a range, or use the sidebar filters for common date ranges.',
      },
    },
  },
};

export const Default: Story = {
  args: {
    className: '',
  },
  parameters: {
    docs: {
      description: {
        story: 'Default calendar with no initial date selection.',
      },
    },
  },
};

export const WithInitialDateRange: Story = {
  args: {
    startDate: new Date('2024-11-04'),
    endDate: new Date('2025-11-04'),
    className: '',
  },
  parameters: {
    docs: {
      description: {
        story: 'Calendar with pre-selected date range.',
      },
    },
  },
};

export const WithCustomClass: Story = {
  args: {
    className: 'shadow-2xl',
  },
  parameters: {
    docs: {
      description: {
        story: 'Calendar with custom styling classes applied.',
      },
    },
  },
};

export const WithStartDateOnly: Story = {
  args: {
    startDate: new Date(),
    endDate: undefined,
    className: '',
  },
  parameters: {
    docs: {
      description: {
        story: 'Calendar with only a start date selected.',
      },
    },
  },
}; 