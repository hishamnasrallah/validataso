import React from "react";
import { Loading } from "./Loading";
import { Meta, StoryObj } from "@storybook/react";

const meta: Meta<typeof Loading> = {
  title: "Components/Loading",
  component: Loading,
  tags: ["autodocs"],
  argTypes: {
    color: {
      control: { type: 'select' },
      options: ['light', 'dark', 'blue'],
    },
    size: {
      control: { type: 'select' },
      options: ['small', 'medium', 'large'],
    },
  },
};

export default meta;
type Story = StoryObj<typeof Loading>;

export const Playground: Story = {
  args: {
    color: "light",
    size: "medium",
  },
};

export const Light: Story = {
  args: {
    color: "light",
    size: "medium",
  },
};

export const Dark: Story = {
  args: {
    color: "dark",
    size: "medium",
  },
};

export const Blue: Story = {
  args: {
    color: "blue",
    size: "medium",
  },
};

export const Small: Story = {
  args: {
    color: "light",
    size: "small",
  },
};

export const Medium: Story = {
  args: {
    color: "light",
    size: "medium",
  },
};

export const Large: Story = {
  args: {
    color: "light",
    size: "large",
  },
};

export const SmallDark: Story = {
  args: {
    color: "dark",
    size: "small",
  },
};

export const LargeBlue: Story = {
  args: {
    color: "blue",
    size: "large",
  },
};
