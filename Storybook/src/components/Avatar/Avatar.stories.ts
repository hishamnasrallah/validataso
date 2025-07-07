import React from "react";
import { Avatar } from "./Avatar";
import { Meta, StoryObj } from "@storybook/react";


const meta: Meta<typeof Avatar> = {
  title: "Components/Avatar",
  component: Avatar,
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
type Story = StoryObj<typeof Avatar>;

export const Playground: Story = {
  args: {
    letter: "M",
    size: "12",
    color: "green",
    type: "rounded",
  },
};