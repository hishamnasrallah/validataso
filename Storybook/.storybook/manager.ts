import { addons } from 'storybook/manager-api';
import { create } from 'storybook/theming';

const theme = create({
  base: 'light',
  brandTitle: 'Validata',
  brandUrl: '/',
  brandImage: '/logo-horizontal.svg',
  brandTarget: '_self',
});

addons.setConfig({
  theme,
}); 