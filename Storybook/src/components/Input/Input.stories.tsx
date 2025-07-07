import React from 'react';
import type { Meta, StoryObj } from '@storybook/react';
import { Input } from './Input';

const meta: Meta<typeof Input> = {
  title: 'Components/Input',
  component: Input,
  parameters: {
    layout: 'centered',
    docs: {
      description: {
        component: 'A flexible text input component with label, icons, tooltip, and hint text support.',
      },
    },
  },
  tags: ['autodocs'],
  argTypes: {
    label: {
      control: 'text',
      description: 'The label text for the input',
    },
    required: {
      control: 'boolean',
      description: 'Whether the field is required (shows * indicator)',
    },
    optionalText: {
      control: 'text',
      description: 'Optional text to show after the label',
    },
    tooltipText: {
      control: 'text',
      description: 'Tooltip text to show on info icon hover',
    },
    placeholder: {
      control: 'text',
      description: 'Placeholder text for the input',
    },
    value: {
      control: 'text',
      description: 'Input value',
    },
    type: {
      control: 'select',
      options: ['text', 'email', 'password', 'number', 'radio', 'checkbox', 'tel', 'switch'],
      description: 'Input type',
    },
    showLeftIcon: {
      control: 'boolean',
      description: 'Whether to show left icon',
    },
    showRightIcon: {
      control: 'boolean',
      description: 'Whether to show right icon',
    },
    isPassword: {
      control: 'boolean',
      description: 'Whether this is a password field with toggle visibility',
    },
    hintText: {
      control: 'text',
      description: 'Hint text to show below the input',
    },
    disabled: {
      control: 'boolean',
      description: 'Whether the input is disabled',
    },
    error: {
      control: 'boolean',
      description: 'Whether the input has an error state',
    },
    size: {
      control: 'select',
      options: ['sm', 'md', 'lg'],
      description: 'Size variant',
    },
    className: {
      control: 'text',
      description: 'Additional CSS classes',
    },
  },
};

export default meta;
type Story = StoryObj<typeof meta>;

// Default story - matches the Figma design
export const Default: Story = {
  args: {
    label: 'Label',
    required: true,
    optionalText: '(Optional)',
    tooltipText: 'Prototype',
    placeholder: 'Email Input Placeholder',
    showLeftIcon: true,
    showRightIcon: true,
    hintText: 'This is a hint text to help user.',
    size: 'md',
  },
};

// Basic text input
export const Basic: Story = {
  args: {
    placeholder: 'Enter your text...',
  },
};

// With label only
export const WithLabel: Story = {
  args: {
    label: 'Full Name',
    placeholder: 'Enter your full name',
  },
};

// Required field
export const Required: Story = {
  args: {
    label: 'Email Address',
    required: true,
    placeholder: 'Enter your email',
    type: 'email',
  },
};

// Optional field
export const Optional: Story = {
  args: {
    label: 'Phone Number',
    required: false,
    optionalText: '(Optional)',
    placeholder: 'Enter your phone number',
  },
};

// With tooltip
export const WithTooltip: Story = {
  args: {
    label: 'API Key',
    tooltipText: 'Your API key can be found in your account settings',
    placeholder: 'Enter your API key',
  },
};

// Password field
export const Password: Story = {
  args: {
    label: 'Password',
    required: true,
    isPassword: true,
    placeholder: 'Enter your password',
  },
};

// With left icon
export const WithLeftIcon: Story = {
  args: {
    label: 'Search',
    showLeftIcon: true,
    placeholder: 'Search for items...',
  },
};

// With right icon
export const WithRightIcon: Story = {
  args: {
    label: 'Add Item',
    showRightIcon: true,
    placeholder: 'Type to add new item...',
  },
};

// With both icons
export const WithBothIcons: Story = {
  args: {
    label: 'Enhanced Input',
    showLeftIcon: true,
    showRightIcon: true,
    placeholder: 'Enter text with icons...',
  },
};

// With hint text
export const WithHintText: Story = {
  args: {
    label: 'Username',
    placeholder: 'Enter username',
    hintText: 'Username must be at least 6 characters long',
  },
};

// Error state
export const ErrorState: Story = {
  args: {
    label: 'Email',
    required: true,
    placeholder: 'Enter your email',
    error: true,
    hintText: 'Please enter a valid email address',
    value: 'invalid-email',
  },
};

// Disabled state
export const Disabled: Story = {
  args: {
    label: 'Disabled Field',
    placeholder: 'This field is disabled',
    disabled: true,
    value: 'Cannot edit this',
  },
};

// Small size
export const SmallSize: Story = {
  args: {
    label: 'Small Input',
    placeholder: 'Small size input',
    size: 'sm',
  },
};

// Medium size (default)
export const MediumSize: Story = {
  args: {
    label: 'Medium Input',
    placeholder: 'Medium size input',
    size: 'md',
  },
};

// Large size
export const LargeSize: Story = {
  args: {
    label: 'Large Input',
    placeholder: 'Large size input',
    size: 'lg',
  },
};

// Complete example (matches Figma design exactly)
export const Complete: Story = {
  args: {
    label: 'Label',
    required: true,
    optionalText: '(Optional)',
    tooltipText: 'Prototype',
    placeholder: 'Email Input Placeholder',
    showLeftIcon: true,
    isPassword: true,
    hintText: 'This is a hint text to help user.',
    size: 'md',
  },
};

// Email input
export const EmailInput: Story = {
  args: {
    label: 'Email Address',
    required: true,
    type: 'email',
    placeholder: 'Enter your email address',
    hintText: 'We\'ll never share your email with anyone else.',
  },
};

// Number input
export const NumberInput: Story = {
  args: {
    label: 'Age',
    type: 'number',
    placeholder: 'Enter your age',
  },
};

// Form-like layout
export const FormLayout: Story = {
  render: () => (
    <div className="space-y-4 w-80">
      <Input
        label="First Name"
        required={true}
        placeholder="Enter your first name"
      />
      <Input
        label="Last Name"
        required={true}
        placeholder="Enter your last name"
      />
      <Input
        label="Email"
        required={true}
        type="email"
        placeholder="Enter your email"
        hintText="We'll use this to send you updates"
      />
      <Input
        label="Password"
        required={true}
        isPassword={true}
        placeholder="Create a password"
        hintText="Password must be at least 8 characters"
      />
      <Input
        label="Phone Number"
        optionalText="(Optional)"
        placeholder="Enter your phone number"
      />
    </div>
  ),
}; 