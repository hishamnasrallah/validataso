import type { Meta, StoryObj } from '@storybook/react';
import AiAlert from './AiAlert';

const meta = {
  title: 'Components/AiAlert',
  component: AiAlert,
  parameters: {
    layout: 'centered',
  },
  tags: ['autodocs'],
  argTypes: {
    type: {
      control: { type: 'select' },
      options: ['default', 'warning'],
    },
    name: {
      control: 'text',
    },
    text: {
      control: 'text',
    },
    link: {
      control: 'text',
    },
  },
} satisfies Meta<typeof AiAlert>;

export default meta;
type Story = StoryObj<typeof meta>;

export const Default: Story = {
  args: {
    type: 'default',
    name: 'AI Assistant Available',
    text: 'Our AI assistant can help you with your tasks. Click to learn more about its capabilities.',
    link: 'https://example.com/ai-help',
  },
};

export const Warning: Story = {
  args: {
    type: 'warning',
    name: 'AI Usage Limit',
    text: 'You are approaching your AI usage limit for this month. Consider upgrading your plan.',
    link: 'https://example.com/upgrade',
  },
};

export const WithoutLink: Story = {
  args: {
    type: 'default',
    name: 'AI Processing',
    text: 'Your request is being processed by our AI system. This may take a few moments.',
    link: '',
  },
};

export const LongText: Story = {
  args: {
    type: 'default',
    name: 'AI Model Update',
    text: 'We have updated our AI model to provide better responses and improved accuracy. The new model includes enhanced natural language processing capabilities and better context understanding.',
    link: 'https://example.com/model-updates',
  },
};
