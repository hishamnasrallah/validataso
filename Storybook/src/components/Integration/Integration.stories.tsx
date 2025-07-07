import type { Meta, StoryObj } from '@storybook/react';
import { Integration } from './Integration';
import { ZapierIcon } from '@/icons/ZapierIcon';

const meta: Meta<typeof Integration> = {
  title: 'Components/Integration',
  component: Integration,
  parameters: {
    layout: 'centered',
  },
  tags: ['autodocs'],
  argTypes: {
    onClick: { action: 'clicked' },
  },
};

export default meta;
type Story = StoryObj<typeof meta>;

export const Zapier: Story = {
  args: {
    integrationIcon: (
      <ZapierIcon className='w-6 h-6'/>
    ),
    integrationName: 'Zapier',
    integrationDescription: 'Automate workflows with 5000+ apps',
    onClick: () => console.log('Zapier integration clicked'),
  },
};

export const Slack: Story = {
  args: {
    integrationIcon: (
      <svg width="32" height="32" viewBox="0 0 32 32" fill="none">
        <rect width="32" height="32" rx="8" fill="#4A154B"/>
        <path d="M12.8 20.8C12.8 22.4 11.6 23.6 10 23.6C8.4 23.6 7.2 22.4 7.2 20.8C7.2 19.2 8.4 18 10 18H12.8V20.8Z" fill="#E01E5A"/>
        <path d="M14 20.8C14 19.2 15.2 18 16.8 18C18.4 18 19.6 19.2 19.6 20.8V25.2C19.6 26.8 18.4 28 16.8 28C15.2 28 14 26.8 14 25.2V20.8Z" fill="#E01E5A"/>
        <path d="M16.8 12.8C15.2 12.8 14 11.6 14 10C14 8.4 15.2 7.2 16.8 7.2C18.4 7.2 19.6 8.4 19.6 10V12.8H16.8Z" fill="#36C5F0"/>
        <path d="M16.8 14C18.4 14 19.6 15.2 19.6 16.8C19.6 18.4 18.4 19.6 16.8 19.6H12.4C10.8 19.6 9.6 18.4 9.6 16.8C9.6 15.2 10.8 14 12.4 14H16.8Z" fill="#36C5F0"/>
      </svg>
    ),
    integrationName: 'Slack',
    integrationDescription: 'Get notifications and collaborate with your team directly in Slack channels.',
    onClick: () => console.log('Slack integration clicked'),
  },
};

export const GoogleDrive: Story = {
  args: {
    integrationIcon: (
      <svg width="32" height="32" viewBox="0 0 32 32" fill="none">
        <rect width="32" height="32" rx="8" fill="#1E88E5"/>
        <path d="M11.2 22L8 16H24L20.8 22H11.2Z" fill="#0F9D58"/>
        <path d="M16 8L20.8 16H11.2L16 8Z" fill="#EA4335"/>
        <path d="M24 16L20.8 22L16 14L20.8 10L24 16Z" fill="#FBBC04"/>
      </svg>
    ),
    integrationName: 'Google Drive',
    integrationDescription: 'Store and access your files securely in the cloud with Google Drive.',
    onClick: () => console.log('Google Drive integration clicked'),
  },
};

export const Notion: Story = {
  args: {
    integrationIcon: (
      <svg width="32" height="32" viewBox="0 0 32 32" fill="none">
        <rect width="32" height="32" rx="8" fill="black"/>
        <path d="M10 8L22 8C23.1 8 24 8.9 24 10V22C24 23.1 23.1 24 22 24H10C8.9 24 8 23.1 8 22V10C8 8.9 8.9 8 10 8Z" fill="white"/>
        <path d="M12 12H20V14H12V12Z" fill="black"/>
        <path d="M12 16H20V18H12V16Z" fill="black"/>
        <path d="M12 20H16V22H12V20Z" fill="black"/>
      </svg>
    ),
    integrationName: 'Notion',
    integrationDescription: 'Sync your data with Notion pages and databases for better organization.',
    onClick: () => console.log('Notion integration clicked'),
  },
};

export const GitHub: Story = {
  args: {
    integrationIcon: (
      <svg width="32" height="32" viewBox="0 0 32 32" fill="none">
        <rect width="32" height="32" rx="8" fill="#181717"/>
        <path d="M16 8C11.6 8 8 11.6 8 16C8 19.4 10.3 22.2 13.4 23.2C13.8 23.3 14 23 14 22.8V21.4C11.8 21.9 11.4 20.4 11.4 20.4C11.1 19.6 10.6 19.4 10.6 19.4C9.8 18.9 10.7 18.9 10.7 18.9C11.6 19 12 19.8 12 19.8C12.8 21.1 14.1 20.7 14.4 20.5C14.5 20 14.7 19.6 15 19.4C12.9 19.1 10.7 18.4 10.7 15.1C10.7 14.2 11 13.5 11.8 12.9C11.7 12.6 11.3 11.8 11.9 10.7C11.9 10.7 12.7 10.4 14.4 11.5C15.1 11.3 15.8 11.2 16.5 11.2C17.2 11.2 17.9 11.3 18.6 11.5C20.3 10.4 21.1 10.7 21.1 10.7C21.7 11.8 21.3 12.6 21.2 12.9C22 13.5 22.3 14.2 22.3 15.1C22.3 18.4 20.1 19.1 18 19.4C18.4 19.7 18.7 20.3 18.7 21.2V22.8C18.7 23 18.9 23.3 19.3 23.2C22.4 22.2 24.7 19.4 24.7 16C24 11.6 20.4 8 16 8Z" fill="white"/>
      </svg>
    ),
    integrationName: 'GitHub',
    integrationDescription: 'Connect your repositories and track issues, commits, and pull requests.',
    onClick: () => console.log('GitHub integration clicked'),
  },
};

export const AllIntegrations: Story = {
  render: () => (
    <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: '16px', maxWidth: '800px' }}>
      <Integration {...(Zapier.args as any)} />
      <Integration {...(Slack.args as any)} />
      <Integration {...(GoogleDrive.args as any)} />
      <Integration {...(Notion.args as any)} />
      <Integration {...(GitHub.args as any)} />
    </div>
  ),
};



