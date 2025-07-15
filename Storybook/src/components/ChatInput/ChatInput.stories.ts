import type { Meta, StoryObj } from '@storybook/react';
import ChatInput from './ChatInput';

const meta = {
  title: 'Components/ChatInput',
  component: ChatInput,
  parameters: {
    layout: 'centered',
  },
  tags: ['autodocs'],
  argTypes: {
    
  },
} satisfies Meta<typeof ChatInput>;

export default meta;
type Story = StoryObj<typeof meta>;

export const Default: Story = {
  args: {
    
  },
};

export const WithPlaceholder: Story = {
  args: {
    
  },
};

export const Interactive: Story = {
  args: {
    
  },
};
