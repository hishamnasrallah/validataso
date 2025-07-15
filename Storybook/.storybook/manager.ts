import { addons } from 'storybook/manager-api';
import { create, themes } from 'storybook/theming';

export const lightTheme = create({
  base: 'light',
  brandTitle: 'Validata',
  brandUrl: '/',
  brandImage: '/logo-horizontal.svg',
  brandTarget: '_self',
  
  colorPrimary: '#0070f3',
  colorSecondary: '#666666',
  
  appBg: '#fafafa',
  appContentBg: '#ffffff',
  appBorderColor: '#eaeaea',
  appBorderRadius: 8,
  
  fontBase: '"Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", "Roboto", "Oxygen", "Ubuntu", "Cantarell", "Fira Sans", "Droid Sans", "Helvetica Neue", sans-serif',
  fontCode: '"Fira Code", "Monaco", "Inconsolata", "Roboto Mono", "Source Code Pro", "Menlo", monospace',
  
  textColor: '#000000',
  textInverseColor: '#ffffff',
  textMutedColor: '#666666',
  
  barTextColor: '#666666',
  barHoverColor: '#000000',
  barSelectedColor: '#000000',
  barBg: '#ffffff',
  
  buttonBg: '#ffffff',
  buttonBorder: '#eaeaea',
  booleanBg: '#eaeaea',
  booleanSelectedBg: '#0070f3',
  
  inputBg: '#ffffff',
  inputBorder: '#eaeaea',
  inputTextColor: '#000000',
  inputBorderRadius: 6,
});

export const darkTheme = create({
  base: 'dark',
  brandTitle: 'Validata',
  brandUrl: '/',
  brandImage: '/logo-horizontal.svg',
  brandTarget: '_self',
  
  colorPrimary: '#0070f3',
  colorSecondary: '#888888',
  
  appBg: '#000000',
  appContentBg: '#111111',
  appBorderColor: '#333333',
  appBorderRadius: 8,
  
  fontBase: '"Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", "Roboto", "Oxygen", "Ubuntu", "Cantarell", "Fira Sans", "Droid Sans", "Helvetica Neue", sans-serif',
  fontCode: '"Fira Code", "Monaco", "Inconsolata", "Roboto Mono", "Source Code Pro", "Menlo", monospace',
  
  textColor: '#ffffff',
  textInverseColor: '#000000',
  textMutedColor: '#888888',
  
  barTextColor: '#888888',
  barHoverColor: '#ffffff',
  barSelectedColor: '#ffffff',
  barBg: '#111111',
  
  buttonBg: '#111111',
  buttonBorder: '#333333',
  booleanBg: '#333333',
  booleanSelectedBg: '#0070f3',
  
  inputBg: '#111111',
  inputBorder: '#333333',
  inputTextColor: '#ffffff',
  inputBorderRadius: 6,
});

addons.setConfig({
  theme: lightTheme,
}); 