import type { Meta, StoryObj } from '@storybook/react';
import { Sidebar as SidebarComponent } from './Sidebar';

const meta: Meta<typeof SidebarComponent> = {
  title: 'Components/Sidebar',
  component: SidebarComponent,
  parameters: {
    layout: 'centered',
    docs: {
      description: {
        component: 'A comprehensive sidebar component with navigation, reports, and user profile sections. Features collapsible sections, interactive elements, and modern design.'
      }
    }
  },
  tags: ['autodocs'],
  argTypes: {
    className: {
      control: 'text',
      description: 'Additional CSS classes to apply to the sidebar'
    }
  }
};

export default meta;
type Story = StoryObj<typeof meta>;

export const Sidebar: Story = {
  args: {},
  parameters: {
    docs: {
      description: {
        story: 'The default sidebar with all sections expanded and interactive elements visible.'
      }
    }
  }
};