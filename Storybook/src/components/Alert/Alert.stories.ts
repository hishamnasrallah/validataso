import type { Meta, StoryObj } from '@storybook/react';
import Alert from './Alert';

const meta = {
  title: 'Components/Alert',
  component: Alert,
  parameters: {
    layout: 'centered',
  },
  tags: ['autodocs'],
  argTypes: {
    type: {
      control: { type: 'select' },
      options: ['success', 'error', 'warning', 'info'],
    },
    text: {
      control: { type: 'text' },
    },
  },
} satisfies Meta<typeof Alert>;

export default meta;
type Story = StoryObj<typeof meta>;

export const Success: Story = {
  args: {
    type: 'success',
    text: 'Your changes have been saved successfully!',
  },
};

export const Error: Story = {
  args: {
    type: 'error',
    text: 'There was an error processing your request. Please try again.',
  },
};

export const Warning: Story = {
  args: {
    type: 'warning',
    text: 'This action cannot be undone. Please proceed with caution.',
  },
};

export const Info: Story = {
  args: {
    type: 'info',
    text: 'New features are available. Check out the latest updates.',
  },
};

export const LongText: Story = {
  args: {
    type: 'info',
    text: 'This is a longer alert message to demonstrate how the component handles multiple lines of text and wrapping behavior when the content exceeds the available width.',
  },
};

export const ShortText: Story = {
  args: {
    type: 'success',
    text: 'Done!',
  },
};
