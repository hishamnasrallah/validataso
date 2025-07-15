import React from "react";
import CopyButton from "./CopyButton";
import { Meta, StoryObj } from "@storybook/react";

const meta: Meta<typeof CopyButton> = {
  title: "Components/CopyButton",
  component: CopyButton,
  tags: ["autodocs"],
  argTypes: {
    text: {
      control: { type: 'text' },
      description: 'Text to be copied and used for accessibility',
    },
    className: {
      control: { type: 'text' },
      description: 'Additional CSS classes to apply',
    },
    onClick: {
      action: 'clicked',
      description: 'Function called when button is clicked',
    },
  },
  args: {
    onClick: () => console.log('Copy button clicked'),
  },
};

export default meta;
type Story = StoryObj<typeof CopyButton>;

export const Playground: Story = {
  args: {
    text: "Hello World",
    className: "",
  },
};

export const Default: Story = {
  args: {
    text: "Copy this text",
  },
};

export const WithCustomClass: Story = {
  args: {
    text: "Styled copy button",
    className: "custom-copy-button",
  },
};

export const LongText: Story = {
  args: {
    text: "This is a very long text that might be copied to the clipboard",
  },
};

export const CodeSnippet: Story = {
  args: {
    text: "const greeting = 'Hello, World!';",
  },
};

export const EmailAddress: Story = {
  args: {
    text: "user@example.com",
  },
};

export const URL: Story = {
  args: {
    text: "https://www.example.com",
  },
};
