import React from "react";
import { BaseRadio } from "./BaseRadio";
import { Meta, StoryObj } from "@storybook/react";

const meta: Meta<typeof BaseRadio> = {
  title: "Components/BaseRadio",
  component: BaseRadio,
  tags: ["autodocs"],
  argTypes: {
    value: {
      control: { type: 'text' },
      description: 'The value of the radio button',
    },
    checked: {
      control: { type: 'boolean' },
      description: 'Whether the radio button is checked',
    },
    disabled: {
      control: { type: 'boolean' },
      description: 'Whether the radio button is disabled',
    },
    onChange: {
      action: 'changed',
      description: 'Callback function when radio button is changed',
    },
  },
};

export default meta;
type Story = StoryObj<typeof BaseRadio>;

export const Playground: Story = {
  args: {
    value: "option1",
    checked: false,
    onChange: (value: string) => console.log('Selected:', value),
  },
};

export const Checked: Story = {
  args: {
    value: "selected",
    checked: true,
    onChange: (value: string) => console.log('Selected:', value),
  },
};

export const Unchecked: Story = {
  args: {
    value: "unselected",
    checked: false,
    onChange: (value: string) => console.log('Selected:', value),
  },
};

// Example of radio group usage
export const RadioGroup: Story = {
  render: () => {
    const [selectedValue, setSelectedValue] = React.useState<string>('option1');
    
    return React.createElement('div', 
      { style: { display: 'flex', flexDirection: 'column', gap: '10px' } },
      React.createElement(BaseRadio, {
        value: "option1",
        checked: selectedValue === 'option1',
        onChange: setSelectedValue
      }),
      React.createElement(BaseRadio, {
        value: "option2",
        checked: selectedValue === 'option2',
        onChange: setSelectedValue
      }),
      React.createElement(BaseRadio, {
        value: "option3", 
        checked: selectedValue === 'option3',
        onChange: setSelectedValue
      })
    );
  },
};
