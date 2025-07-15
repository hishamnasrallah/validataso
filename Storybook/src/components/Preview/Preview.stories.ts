import Preview from "./Preview";
import type { Meta, StoryObj } from '@storybook/react';


const meta: Meta<typeof Preview> = {
    title: 'Components/Preview',
    component: Preview,
    parameters: {
      layout: 'centered',
    },
    tags: ['autodocs'],
    argTypes: {
    },
 };

  export default meta;
  type Story = StoryObj<typeof meta>;
  
  export const Default: Story = {
  };
  