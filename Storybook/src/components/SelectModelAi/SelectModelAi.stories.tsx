import type { Meta, StoryObj } from '@storybook/react';
import SelectModelAI from './SelectModelAi';

const meta = {
  title: 'Components/SelectModelAI',
  component: SelectModelAI,
  parameters: {
    layout: 'centered',
  },
  tags: ['autodocs'],
} satisfies Meta<typeof SelectModelAI>;

export default meta;
type Story = StoryObj<typeof meta>;

export const Default: Story = {};

export const WithMultipleModels: Story = {};

export const OpenAIModels: Story = {};

export const AnthropicModels: Story = {};

export const GoogleModels: Story = {};

export const MixedProviders: Story = {}; 