import type { Meta, StoryObj } from '@storybook/react';
import Modal from './Modal';
import CopyButton from '../CopyButton/CopyButton';

const meta: Meta<typeof Modal> = {
  title: 'Components/Modal',
  component: Modal,
  parameters: {
    layout: 'centered',
  },
  tags: ['autodocs'],
  argTypes: {
    open: {
      control: 'boolean',
    },
    title: {
      control: 'text',
    },
    onClose: {
      action: 'closed',
    },
    children: {
      control: 'text',
    },
    rightItem: {
      control: 'text',
    },
  },
};

export default meta;
type Story = StoryObj<typeof meta>;

export const Default: Story = {
  args: {
    open: true,
    title: 'Modal Title',
    children: 'This is the modal content.',
    rightItem: <CopyButton text="link" onClick={() => {}} />,
    onClose: () => {},
  },
};

export const WithRightItem: Story = {
  args: {
    open: true,
    title: 'Modal with Right Item',
    children: 'This modal has a right item in the header.',
    rightItem: 'Save',
    onClose: () => {},
  },
};

export const LongContent: Story = {
  args: {
    open: true,
    title: 'Modal with Long Content',
    children: 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur.',
    rightItem: 'Action',
    onClose: () => {},
  },
};

export const Closed: Story = {
  args: {
    open: false,
    title: 'Closed Modal',
    children: 'This modal is closed.',
    rightItem: null,
    onClose: () => {},
  },
};
