import type { Meta, StoryObj } from '@storybook/react';
import Chat from './Chat';

const meta = {
  title: 'Components/Chat',
  component: Chat,
  parameters: {
    layout: 'centered',
  },
  tags: ['autodocs'],
  argTypes: {
    type: {
      control: 'select',
      options: ['chat', 'analysis'],
    },
    messages: {
        control: 'object',
    },
  },
} satisfies Meta<typeof Chat>;

export default meta;
type Story = StoryObj<typeof meta>;

export const Default: Story = {
  args: {
    type: 'chat',
    messages: []
  },
};

export const ChatWithMessages: Story = {
    args: {
        type: 'chat',
        messages: [
            {
                id: '1',
                content: 'Hello, how are you?',
                role: 'user'
            },
            {
                id: '2',
                content: 'Hey Maher! 👋<br/><br/>I can assist you with <b>creating surveys</b> based on files you upload or help design surveys by identifying key information needed to define clear objectives.<br/><br/>To get started, simply let me know:<br/><ol><li><b>The topic of your survey</b></li><li><b>How many questions you\'d like to include</b></li><li><b>The goal you want to achieve with this survey</b></li></ol><br/>Is there a particular type of survey you\'re looking to create?',
                role: 'assistant'
            }
        ]
    }
}