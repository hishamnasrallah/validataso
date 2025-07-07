import React from "react";
import ButtonIcon from "./ButtonIcon";
import { Meta, StoryObj } from "@storybook/react";
import { AiIcon } from '@/icons/AiIcon';
import { DevIcon } from '@/icons/DevIcon';
import { ConnectionIcon } from '@/icons/ConnectionIcon';
import { Connection2Icon } from '@/icons/Connection2Icon';
import { RequirementIcon } from '@/icons/RequirementIcon';
import { EmojiIcon } from '@/icons/EmojiIcon';
import { ArtIcon } from '@/icons/ArtIcon';
import { AdjustIcon } from '@/icons/AdjustIcon';
import { BoltIcon } from '@/icons/BoltIcon';
import { ItalicIcon } from '@/icons/ItalicIcon';
import { UnderlineIcon } from '@/icons/UnderlineIcon';
import { StrikethroughIcon } from '@/icons/StrikethroughIcon';
import { RemoveFormatIcon } from '@/icons/RemoveFormatIcon';
import { AcceptIcon } from '@/icons/AcceptIcon';
import { AlertIcon } from '@/icons/AlertIcon';
import { ArrowBottomIcon } from '@/icons/ArrowBottomIcon';
import { AttachDocumentIcon } from '@/icons/AttachDocumentIcon';
import { CheckIcon } from '@/icons/CheckIcon';
import { ChevronBottomIcon } from '@/icons/ChevronBottomIcon';
import { ChevronLeftIcon } from '@/icons/ChevronLeftIcon';
import { ChevronRightIcon } from '@/icons/ChevronRightIcon';
import { ChevronTopIcon } from '@/icons/ChevronTopIcon';
import { CloseIcon } from '@/icons/CloseIcon';
import { CopyIcon } from '@/icons/CopyIcon';
import { DeclineIcon } from '@/icons/DeclineIcon';
import { DownloadIcon } from '@/icons/DownloadIcon';
import { EyeIcon } from '@/icons/EyeIcon';
import { GoogleIcon } from '@/icons/GoogleIcon';
import { LinkIcon } from '@/icons/LinkIcon';
import { LockIcon } from '@/icons/LockIcon';
import { PlusIcon } from '@/icons/PlusIcon';
import { SearchIcon } from '@/icons/SearchIcon';
import { SettingsIcon } from '@/icons/SettingsIcon';
import { UserIcon } from '@/icons/UserIcon';
import { UsersIcon } from '@/icons/UsersIcon';
import { WorldIcon } from '@/icons/WorldIcon';
import { AttachmentIcon } from '@/icons/AttachmentIcon';
import { BookIcon } from '@/icons/BookIcon';
import { ChartIcon } from '@/icons/ChartIcon';
import { Check2Icon } from '@/icons/Check2Icon';
import { ChevronSelectorVerticalIcon } from '@/icons/ChevronSelectorVerticalIcon';
import { ChipIcon } from '@/icons/ChipIcon';
import { CloudIcon } from '@/icons/CloudIcon';
import { CloudOffIcon } from '@/icons/CloudOffIcon';
import { ColorsIcon } from '@/icons/ColorsIcon';
import { DateIcon } from '@/icons/DateIcon';
import { DocumentChartIcon } from '@/icons/DocumentChartIcon';
import { DotsHorizontalIcon } from '@/icons/DotsHorizontalIcon';
import { EnterIcon } from '@/icons/EnterIcon';
import { File2Icon } from '@/icons/File2Icon';
import { File3Icon } from '@/icons/File3Icon';
import { HelpIcon } from '@/icons/HelpIcon';
import { InfoFillIcon } from '@/icons/InfoFillIcon';
import { InfoNeutralIcon } from '@/icons/InfoNeutralIcon';
import { LayersIcon } from '@/icons/LayersIcon';
import { LogoutIcon } from '@/icons/LogoutIcon';
import { MessageIcon } from '@/icons/MessageIcon';
import { PlansIcon } from '@/icons/PlansIcon';
import { PublishIcon } from '@/icons/PublishIcon';
import { RefreshIcon } from '@/icons/RefreshIcon';
import { TerminateIcon } from '@/icons/TerminateIcon';
import { UpgradeIcon } from '@/icons/UpgradeIcon';
import { UserAddIcon } from '@/icons/UserAddIcon';
import { VectorIcon } from '@/icons/VectorIcon';
import { Vector1Icon } from '@/icons/Vector1Icon';
import { Vector2Icon } from '@/icons/Vector2Icon';
import { Vector3Icon } from '@/icons/Vector3Icon';
import { Vector4Icon } from '@/icons/Vector4Icon';
import { Vector5Icon } from '@/icons/Vector5Icon';
import { Vector6Icon } from '@/icons/Vector6Icon';
import { Vector7Icon } from '@/icons/Vector7Icon';
import { Vector8Icon } from '@/icons/Vector8Icon';
import { Vector9Icon } from '@/icons/Vector9Icon';
import { Vector10Icon } from '@/icons/Vector10Icon';
import { Vector11Icon } from '@/icons/Vector11Icon';
import { EnterReverseIcon } from '@/icons/EnterReverseIcon';
import { EyeHiddenIcon } from '@/icons/EyeHiddenIcon';
import { Link2Icon } from '@/icons/Link2Icon';
import { Link3Icon } from '@/icons/Link3Icon';
import { ResizeInputIcon } from '@/icons/ResizeInputIcon';
import { TimeRefreshIcon } from '@/icons/TimeRefreshIcon';
import { Vector20Icon } from '@/icons/Vector20Icon';
import { Vector21Icon } from '@/icons/Vector21Icon';
import { Vector22Icon } from '@/icons/Vector22Icon';
import { Vector23Icon } from '@/icons/Vector23Icon';
import { Vector24Icon } from '@/icons/Vector24Icon';
import { Vector25Icon } from '@/icons/Vector25Icon';
import { Vector26Icon } from '@/icons/Vector26Icon';
import { Vector27Icon } from '@/icons/Vector27Icon';
import { Vector28Icon } from '@/icons/Vector28Icon';
import { Vector31Icon } from '@/icons/Vector31Icon';
import { Vector32Icon } from '@/icons/Vector32Icon';
import { LoadingBlueIcon } from '@/icons/LoadingBlueIcon';
import { LoadingDarkIcon } from '@/icons/LoadingDarkIcon';
import { LoadingLightIcon } from '@/icons/LoadingLightIcon';

const iconMap = {
  AiIcon,
  DevIcon,
  ConnectionIcon,
  Connection2Icon,
  RequirementIcon,
  EmojiIcon,
  ArtIcon,
  AdjustIcon,
  BoltIcon,
  ItalicIcon,
  UnderlineIcon,
  StrikethroughIcon,
  RemoveFormatIcon,
  AcceptIcon,
  AlertIcon,
  ArrowBottomIcon,
  AttachDocumentIcon,
  CheckIcon,
  ChevronBottomIcon,
  ChevronLeftIcon,
  ChevronRightIcon,
  ChevronTopIcon,
  CloseIcon,
  CopyIcon,
  DeclineIcon,
  DownloadIcon,
  EyeIcon,
  GoogleIcon,
  LinkIcon,
  LockIcon,
  PlusIcon,
  SearchIcon,
  SettingsIcon,
  UserIcon,
  UsersIcon,
  WorldIcon,
  AttachmentIcon,
  BookIcon,
  ChartIcon,
  Check2Icon,
  ChevronSelectorVerticalIcon,
  ChipIcon,
  CloudIcon,
  CloudOffIcon,
  ColorsIcon,
  DateIcon,
  DocumentChartIcon,
  DotsHorizontalIcon,
  EnterIcon,
  File2Icon,
  File3Icon,
  HelpIcon,
  InfoFillIcon,
  InfoNeutralIcon,
  LayersIcon,
  LogoutIcon,
  MessageIcon,
  PlansIcon,
  PublishIcon,
  RefreshIcon,
  TerminateIcon,
  UpgradeIcon,
  UserAddIcon,
  VectorIcon,
  Vector1Icon,
  Vector2Icon,
  Vector3Icon,
  Vector4Icon,
  Vector5Icon,
  Vector6Icon,
  Vector7Icon,
  Vector8Icon,
  Vector9Icon,
  Vector10Icon,
  Vector11Icon,
  EnterReverseIcon,
  EyeHiddenIcon,
  Link2Icon,
  Link3Icon,
  ResizeInputIcon,
  TimeRefreshIcon,
  Vector20Icon,
  Vector21Icon,
  Vector22Icon,
  Vector23Icon,
  Vector24Icon,
  Vector25Icon,
  Vector26Icon,
  Vector27Icon,
  Vector28Icon,
  Vector31Icon,
  Vector32Icon,
  LoadingBlueIcon,
  LoadingDarkIcon,
  LoadingLightIcon,
} as const;

type IconName = keyof typeof iconMap;

const meta: Meta<typeof ButtonIcon> = {
  title: "Components/ButtonIcon",
  component: ButtonIcon,
  tags: ["autodocs"],
  argTypes: {
    size: {
      control: 'select',
      options: ['xs', 'sm', 'md'],
    },
    variant: {
      control: 'select',
      options: ['primary', 'secondary', 'destructive'],
    },
    icon: {
      control: 'select',
      options: Object.keys(iconMap),
    },
    disabled: {
      control: 'boolean',
    },
    destructive: {
      control: 'boolean',
    },
  },
  render: (args) => {
    const { icon, ...restArgs } = args;
    
    const iconElement = icon && iconMap[icon as IconName] ? 
      React.createElement(iconMap[icon as IconName]!) : React.createElement(PlusIcon);
    
    return React.createElement(ButtonIcon, {
      ...restArgs,
      icon: iconElement,
      onClick: () => console.log('ButtonIcon clicked'),
    });
  },
};

export default meta;
type Story = StoryObj<typeof ButtonIcon>;

export const Playground: Story = {
  args: {
    icon: 'PlusIcon',
    size: 'md',
    variant: 'primary',
    disabled: false,
    destructive: false,
  },
};

export const AllSizes: Story = {
  render: () => (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '16px', alignItems: 'flex-start' }}>
      <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
        <span style={{ minWidth: '60px', fontSize: '14px', color: '#666' }}>XS:</span>
        <ButtonIcon size="xs" variant="primary" icon={<PlusIcon/>} onClick={() => {}} />
      </div>
      <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
        <span style={{ minWidth: '60px', fontSize: '14px', color: '#666' }}>SM:</span>
        <ButtonIcon size="sm" variant="primary" icon={<PlusIcon/>} onClick={() => {}} />
      </div>
      <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
        <span style={{ minWidth: '60px', fontSize: '14px', color: '#666' }}>MD:</span>
        <ButtonIcon size="md" variant="primary" icon={<PlusIcon/>} onClick={() => {}} />
      </div>
    </div>
  ),
};

export const Primary: Story = {
  args: {
    icon: 'PlusIcon',
    size: 'md',
    variant: 'primary',
  },
};

export const Secondary: Story = {
  args: {
    icon: 'SettingsIcon',
    size: 'md',
    variant: 'secondary',
  },
};

export const Destructive: Story = {
  args: {
    icon: 'CloseIcon',
    size: 'md',
    variant: 'destructive',
  },
};

export const Disabled: Story = {
  args: {
    icon: 'PlusIcon',
    size: 'md',
    variant: 'primary',
    disabled: true,
  },
};

export const AllVariants: Story = {
  render: () => (
    <div style={{ display: 'flex', gap: '16px', alignItems: 'center' }}>
      <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', alignItems: 'center' }}>
        <span style={{ fontSize: '14px', color: '#666' }}>Primary</span>
        <ButtonIcon variant="primary" icon={<PlusIcon/>} onClick={() => {}} />
      </div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', alignItems: 'center' }}>
        <span style={{ fontSize: '14px', color: '#666' }}>Secondary</span>
        <ButtonIcon variant="secondary" icon={<SettingsIcon/>} onClick={() => {}} />
      </div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', alignItems: 'center' }}>
        <span style={{ fontSize: '14px', color: '#666' }}>Destructive</span>
        <ButtonIcon variant="destructive" icon={<CloseIcon/>} onClick={() => {}} />
      </div>
    </div>
  ),
};

export const CommonIcons: Story = {
  render: () => (
    <div style={{ display: 'flex', gap: '12px', alignItems: 'center', flexWrap: 'wrap' }}>
      <ButtonIcon variant="primary" icon={<PlusIcon/>} onClick={() => {}} />
      <ButtonIcon variant="primary" icon={<CloseIcon/>} onClick={() => {}} />
      <ButtonIcon variant="primary" icon={<SettingsIcon/>} onClick={() => {}} />
      <ButtonIcon variant="primary" icon={<SearchIcon/>} onClick={() => {}} />
      <ButtonIcon variant="primary" icon={<DownloadIcon/>} onClick={() => {}} />
      <ButtonIcon variant="primary" icon={<CopyIcon/>} onClick={() => {}} />
      <ButtonIcon variant="primary" icon={<EyeIcon/>} onClick={() => {}} />
      <ButtonIcon variant="primary" icon={<UserIcon/>} onClick={() => {}} />
      <ButtonIcon variant="primary" icon={<HelpIcon/>} onClick={() => {}} />
      <ButtonIcon variant="primary" icon={<RefreshIcon/>} onClick={() => {}} />
    </div>
  ),
};
