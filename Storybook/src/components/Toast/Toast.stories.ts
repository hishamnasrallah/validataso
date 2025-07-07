import type { Meta, StoryObj } from '@storybook/react';
import Toast, { ToastVariant } from './Toast';

const meta: Meta<typeof Toast> = {
  title: 'Components/Toast',
  component: Toast,
  parameters: {
    layout: 'centered',
    docs: {
      description: {
        component: 'Toast component for displaying notifications with different variants (success, error, warning, info).',
      },
    },
  },
  tags: ['autodocs'],
  argTypes: {
    variant: {
      control: { type: 'select' },
      options: ['success', 'error', 'warning', 'info'] as ToastVariant[],
      description: 'The variant of the toast',
    },
    title: {
      control: { type: 'text' },
      description: 'The main title text of the toast',
    },
    description: {
      control: { type: 'text' },
      description: 'Optional description text below the title',
    },
    onClose: {
      action: 'closed',
      description: 'Callback function when close button is clicked',
    },
    className: {
      control: { type: 'text' },
      description: 'Additional CSS classes',
    },
  },
  args: {
    title: 'Toast title',
    onClose: () => console.log('Toast closed'),
  },
};

export default meta;
type Story = StoryObj<typeof meta>;

export const Success: Story = {
  args: {
    variant: 'success',
    title: 'Success!',
    description: 'Your action was completed successfully.',
  },
};

export const Error: Story = {
  args: {
    variant: 'error',
    title: 'Error occurred',
    description: 'Something went wrong. Please try again.',
  },
};

export const Warning: Story = {
  args: {
    variant: 'warning',
    title: 'Warning',
    description: 'Please review your settings before continuing.',
  },
};

export const Info: Story = {
  args: {
    variant: 'info',
    title: 'Information',
    description: 'Here is some helpful information for you.',
  },
};

export const WithoutDescription: Story = {
  args: {
    variant: 'success',
    title: 'Simple toast without description',
  },
};

export const WithoutCloseButton: Story = {
  args: {
    variant: 'success',
    title: 'Toast without close button',
    description: 'This toast cannot be dismissed manually.',
    onClose: undefined,
  },
};

export const LongText: Story = {
  args: {
    variant: 'info',
    title: 'This is a very long toast title that might wrap to multiple lines',
    description: 'This is a very long description that demonstrates how the toast handles longer text content and wrapping behavior.',
  },
};

export const Interactive: Story = {
  args: {
    variant: 'success',
    title: 'Interactive toast',
    description: 'Click the close button to dismiss this toast.',
  },
  parameters: {
    docs: {
      description: {
        story: 'This story demonstrates the interactive close functionality of the toast component.',
      },
    },
  },
}; 