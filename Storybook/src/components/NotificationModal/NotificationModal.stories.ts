import type { Meta, StoryObj } from '@storybook/react';
import NotificationModal from './NotificationModal';

const meta: Meta<typeof NotificationModal> = {
  title: 'Components/NotificationModal',
  component: NotificationModal,
  parameters: {
    layout: 'centered',
  },
  tags: ['autodocs'],
  argTypes: {
    isOpen: {
      control: 'boolean',
      description: 'Whether the notification modal is open',
    },
    onClose: {
      action: 'closed',
      description: 'Function called when modal is closed',
    },
  },
};

export default meta;
type Story = StoryObj<typeof meta>;

export const Default: Story = {
  args: {
    isOpen: true,
    onClose: () => {},
  },
};

export const Closed: Story = {
  args: {
    isOpen: false,
    onClose: () => {},
  },
};

export const WithNotifications: Story = {
  args: {
    isOpen: true,
    onClose: () => {},
  },
  parameters: {
    docs: {
      description: {
        story: 'Notification modal with example notifications displayed',
      },
    },
  },
};
