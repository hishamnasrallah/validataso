import React from "react";
import { Tooltip } from "./Tooltip";
import { Meta, StoryObj } from "@storybook/react";
import { Button } from "../Button/Button";
import { InfoFillIcon } from "../../icons/InfoFillIcon";

const meta: Meta<typeof Tooltip> = {
  title: "Components/Tooltip",
  component: Tooltip,
  tags: ["autodocs"],
  argTypes: {
    direction: {
      control: 'select',
      options: ['top', 'bottom', 'left', 'right'],
    },
    text: {
      control: 'text',
    },
    variation: {
      control: 'select',
      options: ['default', 'blur'],
    },
  },
};

export default meta;
type Story = StoryObj<typeof Tooltip>;

export const Playground: Story = {
  args: {
    text: "This is a tooltip",
    direction: "top",
  },
  render: (args) => (
    <Tooltip {...args}>
      <InfoFillIcon className="w-12" />
    </Tooltip>
  ),
};

export const Top: Story = {
  args: {
    text: "Tooltip on top",
    direction: "top",
  },
  render: (args) => (
    <Tooltip {...args}>
      <Button>Top tooltip</Button>
    </Tooltip>
  ),
};

export const Bottom: Story = {
  args: {
    text: "Tooltip on bottom",
    direction: "bottom",
  },
  render: (args) => (
    <Tooltip {...args}>
      <Button>Bottom tooltip</Button>
    </Tooltip>
  ),
};

export const Left: Story = {
  args: {
    text: "Tooltip on left",
    direction: "left",
  },
  render: (args) => (
    <Tooltip {...args}>
      <Button>Left tooltip</Button>
    </Tooltip>
  ),
};

export const Right: Story = {
  args: {
    text: "Tooltip on right",
    direction: "right",
  },
  render: (args) => (
    <Tooltip {...args}>
      <Button>Right tooltip</Button>
    </Tooltip>
  ),
};

export const LongText: Story = {
  args: {
    text: "This is a very long tooltip text that should wrap properly and demonstrate how the tooltip handles longer content",
    direction: "top",
  },
  render: (args) => (
    <Tooltip {...args}>
      <Button>Long tooltip</Button>
    </Tooltip>
  ),
};

export const WithCustomChild: Story = {
  args: {
    text: "Custom element tooltip",
    direction: "top",
  },
  render: (args) => (
    <Tooltip {...args}>
      <InfoFillIcon className="w-4 h-4" />
    </Tooltip>
  ),
};
