import React from "react";
import InviteButton from "./InviteButton";
import { Meta, StoryObj } from "@storybook/react";

const meta: Meta<typeof InviteButton> = {
  title: "Components/InviteButton",
  component: InviteButton,
  tags: ["autodocs"],
  argTypes: {
    text: {
      control: { type: 'text' },
      description: 'The text to display on the button',
    },
    onClick: {
      action: 'clicked',
      description: 'Function called when button is clicked',
    },
  },
};

export default meta;
type Story = StoryObj<typeof InviteButton>;

export const Default: Story = {
  args: {
    text: "Invite Team",
    onClick: () => console.log("Invite button clicked"),
  },
};

export const LongText: Story = {
  args: {
    text: "Invite Team Members to Collaborate",
    onClick: () => console.log("Invite button clicked"),
  },
};

export const ShortText: Story = {
  args: {
    text: "Invite",
    onClick: () => console.log("Invite button clicked"),
  },
};
