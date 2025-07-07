import type { Meta, StoryObj } from '@storybook/react';
import UpgradeInfo from './UpdradeInfo';

const meta = {
  title: 'Components/UpgradeInfo',
  component: UpgradeInfo,
  parameters: {
    layout: 'centered',
  },
  tags: ['autodocs'],
  argTypes: {
    onClick: {
      action: 'clicked',
    },
  },
} satisfies Meta<typeof UpgradeInfo>;

export default meta;
type Story = StoryObj<typeof meta>;

export const Default: Story = {
  args: {},
};

export const WithClickHandler: Story = {
  args: {
    onClick: () => console.log('Upgrade button clicked'),
  },
};

export const Interactive: Story = {
  args: {
    onClick: () => alert('Redirecting to upgrade page...'),
  },
};
