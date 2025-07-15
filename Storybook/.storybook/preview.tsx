import type { Decorator, Preview } from '@storybook/nextjs'
import { withThemeByClassName } from '@storybook/addon-themes';
import React from 'react';

import '../src/app/globals.css';
import './theme.css';
import './geist-layout.css';

const preview: Preview = {
  parameters: {
    layout: 'centered',
    controls: {
      matchers: {
       color: /(background|color)$/i,
       date: /Date$/i,
      },
    },
    backgrounds: {
      default: 'light',
      values: [
        {
          name: 'light',
          value: '#fafafa',
        },
        {
          name: 'dark',
          value: '#000000',
        },
        {
          name: 'white',
          value: '#ffffff',
        },
      ],
    },
  },
  decorators: [
    withThemeByClassName({
      themes: {
        light: 'storybook-theme-light',
        dark: 'storybook-theme-dark',
      },
      defaultTheme: 'light',
    }),
    (Story) => (
      <div className="storybook-container">
        <Story />
      </div>
    ),
  ],
  
};

export default preview;