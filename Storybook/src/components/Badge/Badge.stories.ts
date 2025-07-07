import React from "react";
import { Badge, BadgeColor, BadgeType, BadgeSize, BadgeCategory } from "./Badge";
import { Meta, StoryObj } from "@storybook/react";
import { PlusIcon } from "@/icons/PlusIcon";

const meta: Meta<typeof Badge> = {
  title: "Components/Badge",
  component: Badge,
  tags: ["autodocs"],
  argTypes: {
    color: {
      control: { type: 'select' },
      options: ['green', 'orange', 'blue', 'red', 'gray'] satisfies BadgeColor[],
    },
    type: {
      control: { type: 'select' },
      options: ['outline', 'flat'] satisfies BadgeType[],
    },
    size: {
      control: { type: 'select' },
      options: ['xs', 'sm'] satisfies BadgeSize[],
    },
    category: {
      control: { type: 'select' },
      options: ['confidence', 'normal', 'user'] satisfies BadgeCategory[],
    },
  },
};

export default meta;
type Story = StoryObj<typeof Badge>;

export const Playground: Story = {
  args: {
    children: "Label",
    color: "blue",
    type: "flat",
    size: "xs",
    category: "normal",
    rightIcon: React.createElement(PlusIcon),
  },
};

// Normal badges with plus icons (from first attachment)
export const NormalBlue: Story = {
  args: {
    children: "Label",
    color: "blue",
    type: "flat",
    size: "xs",
    category: "normal",
    rightIcon: React.createElement(PlusIcon),
  },
};

export const NormalGreen: Story = {
  args: {
    children: "Label",
    color: "green",
    type: "flat",
    size: "xs",
    category: "normal",
    rightIcon: React.createElement(PlusIcon),
  },
};

export const NormalRed: Story = {
  args: {
    children: "Label",
    color: "red",
    type: "flat",
    size: "xs",
    category: "normal",
    rightIcon: React.createElement(PlusIcon),
  },
};

export const NormalOrange: Story = {
  args: {
    children: "Label",
    color: "orange",
    type: "flat",
    size: "xs",
    category: "normal",
    rightIcon: React.createElement(PlusIcon),
  },
};

// User badges (from second attachment)
export const UserBadge: Story = {
  args: {
    children: "Maher Jilani",
    color: "green",
    type: "flat",
    size: "xs",
    category: "user",
    leftIcon: React.createElement("span", { className: "w-4 h-4 bg-green-600 rounded-full flex items-center justify-center text-white text-xs font-bold" }, "M"),
  },
};

// Confidence badges (from third attachment)
export const HighConfidence: Story = {
  args: {
    children: "High confidence",
    color: "green",
    type: "flat",
    size: "xs",
    category: "confidence",
  },
};

export const ModerateConfidence: Story = {
  args: {
    children: "Moderate confidence",
    color: "orange",
    type: "flat",
    size: "xs",
    category: "confidence",
  },
};

export const LowConfidence: Story = {
  args: {
    children: "Low confidence",
    color: "red",
    type: "flat",
    size: "xs",
    category: "confidence",
  },
};

// Outline variants
export const OutlineBlue: Story = {
  args: {
    children: "Label",
    color: "blue",
    type: "outline",
    size: "xs",
    category: "normal",
    rightIcon: React.createElement(PlusIcon),
  },
};

export const OutlineGreen: Story = {
  args: {
    children: "Label",
    color: "green",
    type: "outline",
    size: "xs",
    category: "normal",
    rightIcon: React.createElement(PlusIcon),
  },
};