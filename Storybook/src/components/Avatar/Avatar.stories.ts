import React from "react";
import { Avatar as AvatarComponent } from "./Avatar";
import { Meta, StoryObj } from "@storybook/react";


const meta: Meta<typeof AvatarComponent> = {
  title: "Components/Avatar",
  component: AvatarComponent,
  tags: ["autodocs"],
  argTypes: {
    color: {
      control: { type: 'select' },
      options: ['green', 'purple'],
    },
    size: {
      control: { type: 'select' },
      options: ['12', '16', '24', '32', '40', '72'],
    },
    type: {
      control: { type: 'select' },
      options: ['rounded', 'square'],
    },
  },
};

export default meta;
type Story = StoryObj<typeof AvatarComponent>;

export const Avatar: Story = {
  args: {
    letter: "M",
    size: "72",
    color: "green",
    type: "rounded",
  },
};