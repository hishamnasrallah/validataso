import React from 'react';
import { Meta, StoryObj } from '@storybook/react';
import Tab from './Tab';
import { UserIcon } from '@/icons/UserIcon';
import { File2Icon } from '@/icons/File2Icon';
import { SettingsIcon } from '@/icons/SettingsIcon';
import { ChartIcon } from '@/icons/ChartIcon';
import { MessageIcon } from '@/icons/MessageIcon';

const meta: Meta<typeof Tab> = {
  title: 'Components/Tab',
  component: Tab,
  parameters: {
    layout: 'centered',
  },
  tags: ['autodocs'],
  argTypes: {
    label: {
      control: 'text',
      description: 'The text label for the tab',
    },
    number: {
      control: 'number',
      description: 'Optional number badge to display',
    },
    size: {
      control: 'select',
      options: ['sm', 'md'],
      description: 'Size variant of the tab',
    },
    disabled: {
      control: 'boolean',
      description: 'Whether the tab is disabled',
    },
    active: {
      control: 'boolean',
      description: 'Whether the tab is active/selected',
    },
    onClick: {
      action: 'clicked',
      description: 'Click handler function',
    },
  },
};

export default meta;
type Story = StoryObj<typeof meta>;

// Default story
export const Default: Story = {
  args: {
    label: 'Profile',
    size: 'md',
    number: 8,
    disabled: false,
    active: false,
    icon: <ChartIcon color="#060510" />,
  },
};

export const SizeComparison: Story = {
  render: () => (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '16px', alignItems: 'flex-start' }}>
      <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
        <Tab
          label="Small"
          number={5}
          size="sm"
          active={true}
        />
        <Tab
          label="Medium"
          number={5}
          size="md"
          active={true}
          icon={<ChartIcon color="#060510" />}
        />
      </div>
    </div>
  ),
  parameters: {
    docs: {
      description: {
        story: 'Comparison of different tab sizes.',
      },
    },
  },
};

// Active state
export const Active: Story = {
  args: {
    label: 'Documents',
    size: 'md',
    active: true,
    disabled: false,
  },
};

// With number badge
export const WithNumber: Story = {
  args: {
    label: 'Messages',
    number: 12,
    size: 'md',
    disabled: false,
    active: false,
  },
};

// Active with number
export const ActiveWithNumber: Story = {
  args: {
    label: 'Analytics',
    number: 5,
    size: 'md',
    active: true,
    disabled: false,
  },
};


export const DisabledWithNumber: Story = {
  args: {
    label: 'Notifications',
    number: 3,
    size: 'md',
    disabled: true,
    active: false,
  },
};

// Small size
export const Small: Story = {
  args: {
    label: 'Profile',
    size: 'sm',
    disabled: false,
    active: false,
  },
};

// Small active
export const SmallActive: Story = {
  args: {
    label: 'Documents',
    size: 'sm',
    active: true,
    disabled: false,
  },
};


// Tab group example
export const TabGroup: Story = {
  render: () => {
    const [activeTab, setActiveTab] = React.useState(0);
    
    const tabs = [
      { label: 'Profile', icon: <UserIcon />, number: undefined },
      { label: 'Documents', icon: <File2Icon />, number: 12 },
      { label: 'Analytics', icon: <ChartIcon />, number: 5 },
      { label: 'Messages', icon: <MessageIcon />, number: 3 },
      { label: 'Settings', icon: <SettingsIcon />, number: undefined },
    ];

    return (
      <div style={{ display: 'flex', gap: '8px', borderBottom: '1px solid #e5e7eb', padding: '0 0 16px 0' }}>
        {tabs.map((tab, index) => (
          <Tab
            key={index}
            label={tab.label}
            number={tab.number}
            size="md"
            active={activeTab === index}
            onClick={() => setActiveTab(index)}
          />
        ))}
      </div>
    );
  },
  parameters: {
    docs: {
      description: {
        story: 'Example of multiple tabs working together as a tab group with interactive state management.',
      },
    },
  },
};


export const StateVariations: Story = {
  render: () => (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
      <div style={{ display: 'flex', gap: '8px' }}>
        <Tab
          label="Default"
          size="md"
        />
        <Tab
          label="Active"

          size="md"
          active={true}
        />
        <Tab
          label="Disabled"

          size="md"
          disabled={true}
        />
      </div>
      <div style={{ display: 'flex', gap: '8px' }}>
        <Tab
          label="With Number"

          number={12}
          size="md"
        />
        <Tab
          label="Active + Number"
  
          number={5}
          size="md"
          active={true}
        />
        <Tab
          label="Disabled + Number"

          number={3}
          size="md"
          disabled={true}
        />
      </div>
    </div>
  ),
  parameters: {
    docs: {
      description: {
        story: 'Overview of all possible tab states and combinations.',
      },
    },
  },
}; 