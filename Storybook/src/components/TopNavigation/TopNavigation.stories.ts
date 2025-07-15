import React from "react";
import TopNavigation from "./TopNavigation";
import { Meta, StoryObj } from "@storybook/react";

const meta: Meta<typeof TopNavigation> = {
  title: "Components/TopNavigation",
  component: TopNavigation,
  tags: ["autodocs"],
  parameters: {
    layout: 'fullscreen',
  },
};

export default meta;
type Story = StoryObj<typeof TopNavigation>;

export const Default: Story = {
  args: {},
};
