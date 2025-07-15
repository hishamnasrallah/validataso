import type { StorybookConfig } from '@storybook/nextjs';

const config: StorybookConfig = {
  "stories": [
    "../src/**/*.mdx",
    "../src/**/*.stories.@(js|jsx|mjs|ts|tsx)"
  ],
  "addons": [
    "@chromatic-com/storybook",
    "@storybook/addon-docs",
    "@storybook/addon-themes"
  ],
  "framework": {
    "name": "@storybook/nextjs",
    "options": {
      nextConfigPath: '../next.config.ts',
    }
  },
  "staticDirs": [
    "..\\public"
  ]
};

export default config;