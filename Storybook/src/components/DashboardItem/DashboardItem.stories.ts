import type { Meta, StoryObj } from '@storybook/react';
import DashboardItem from './DashboardItem';

const meta = {
  title: 'Components/DashboardItem',
  component: DashboardItem,
  parameters: {
    layout: 'centered',
  },
  tags: ['autodocs'],
  argTypes: {
    name: {
      control: { type: 'text' },
    },
    description: {
      control: { type: 'text' },
    },
  },
} satisfies Meta<typeof DashboardItem>;

export default meta;
type Story = StoryObj<typeof meta>;

export const Default: Story = {
  args: {
    name: 'Demo project',
    description: 'This is a sample dashboard item',
  },
};

export const WithoutDescription: Story = {
  args: {
    name: 'Simple Project',
  },
};

export const LongName: Story = {
  args: {
    name: 'Very Long Project Name That Might Need Truncation',
    description: 'A project with a very long name to test how the component handles overflow',
  },
};

export const LongDescription: Story = {
  args: {
    name: 'Complex Project',
    description: 'This is a very detailed description of a complex project that contains multiple sentences and a lot of information about what the project does and how it works.',
  },
};

export const EmptyState: Story = {
  args: {},
};
