import React from 'react';
import { AiIcon } from './AiIcon';
import { DevIcon } from './DevIcon';
import { ConnectionIcon } from './ConnectionIcon';
import { Connection2Icon } from './Connection2Icon';
import { RequirementIcon } from './RequirementIcon';
import { EmojiIcon } from './EmojiIcon';
import { ArtIcon } from './ArtIcon';
import { AdjustIcon } from './AdjustIcon';
import { BoltIcon } from './BoltIcon';
import { ItalicIcon } from './ItalicIcon';
import { UnderlineIcon } from './UnderlineIcon';
import { StrikethroughIcon } from './StrikethroughIcon';
import { RemoveFormatIcon } from './RemoveFormatIcon';
import { AcceptIcon } from './AcceptIcon';
import { AlertIcon } from './AlertIcon';
import { ArrowBottomIcon } from './ArrowBottomIcon';
import { AttachDocumentIcon } from './AttachDocumentIcon';
import { CheckIcon } from './CheckIcon';
import { ChevronBottomIcon } from './ChevronBottomIcon';
import { ChevronLeftIcon } from './ChevronLeftIcon';
import { ChevronRightIcon } from './ChevronRightIcon';
import { ChevronTopIcon } from './ChevronTopIcon';
import { CloseIcon } from './CloseIcon';
import { CopyIcon } from './CopyIcon';
import { DeclineIcon } from './DeclineIcon';
import { DownloadIcon } from './DownloadIcon';
import { EyeIcon } from './EyeIcon';
import { GoogleIcon } from './GoogleIcon';
import { LinkIcon } from './LinkIcon';
import { LockIcon } from './LockIcon';
import { PlusIcon } from './PlusIcon';
import { SearchIcon } from './SearchIcon';
import { SettingsIcon } from './SettingsIcon';
import { UserIcon } from './UserIcon';
import { UsersIcon } from './UsersIcon';
import { WorldIcon } from './WorldIcon';
import { AttachmentIcon } from './AttachmentIcon';
import { BookIcon } from './BookIcon';
import { ChartIcon } from './ChartIcon';
import { Check2Icon } from './Check2Icon';
import { ChevronSelectorVerticalIcon } from './ChevronSelectorVerticalIcon';
import { ChipIcon } from './ChipIcon';
import { CloudIcon } from './CloudIcon';
import { CloudOffIcon } from './CloudOffIcon';
import { ColorsIcon } from './ColorsIcon';
import { DateIcon } from './DateIcon';
import { DocumentChartIcon } from './DocumentChartIcon';
import { DotsHorizontalIcon } from './DotsHorizontalIcon';
import { EnterIcon } from './EnterIcon';
import { File2Icon } from './File2Icon';
import { File3Icon } from './File3Icon';
import { HelpIcon } from './HelpIcon';
import { InfoFillIcon } from './InfoFillIcon';
import { InfoNeutralIcon } from './InfoNeutralIcon';
import { LayersIcon } from './LayersIcon';
import { LogoutIcon } from './LogoutIcon';
import { MessageIcon } from './MessageIcon';
import { PlansIcon } from './PlansIcon';
import { PublishIcon } from './PublishIcon';
import { RefreshIcon } from './RefreshIcon';
import { TerminateIcon } from './TerminateIcon';
import { UpgradeIcon } from './UpgradeIcon';
import { UserAddIcon } from './UserAddIcon';
import { VectorIcon } from './VectorIcon';
import { Vector1Icon } from './Vector1Icon';
import { Vector2Icon } from './Vector2Icon';
import { Vector3Icon } from './Vector3Icon';
import { Vector4Icon } from './Vector4Icon';
import { Vector5Icon } from './Vector5Icon';
import { Vector6Icon } from './Vector6Icon';
import { Vector7Icon } from './Vector7Icon';
import { Vector8Icon } from './Vector8Icon';
import { Vector9Icon } from './Vector9Icon';
import { Vector10Icon } from './Vector10Icon';
import { Vector11Icon } from './Vector11Icon';
import { EnterReverseIcon } from './EnterReverseIcon';
import { EyeHiddenIcon } from './EyeHiddenIcon';
import { Link2Icon } from './Link2Icon';
import { Link3Icon } from './Link3Icon';
import { ResizeInputIcon } from './ResizeInputIcon';
import { TimeRefreshIcon } from './TimeRefreshIcon';
import { Vector20Icon } from './Vector20Icon';
import { Vector21Icon } from './Vector21Icon';
import { Vector22Icon } from './Vector22Icon';
import { Vector23Icon } from './Vector23Icon';
import { Vector24Icon } from './Vector24Icon';
import { Vector25Icon } from './Vector25Icon';
import { Vector26Icon } from './Vector26Icon';
import { Vector27Icon } from './Vector27Icon';
import { Vector28Icon } from './Vector28Icon';
import { CameraIcon } from './CameraIcon';
import { TranslateIcon } from './TranslateIcon';
import { Vector31Icon } from './Vector31Icon';
import { Vector32Icon } from './Vector32Icon';
import { LoadingBlueIcon } from './LoadingBlueIcon';
import { LoadingDarkIcon } from './LoadingDarkIcon';
import { LoadingLightIcon } from './LoadingLightIcon';
import { ChatMaxHoverIcon } from './ChatMaxHoverIcon';
import { ChatMaxIcon } from './ChatMaxIcon';
import { ChatMinIcon } from './ChatMinIcon';
import { ChatMinHoverIcon } from './ChatMinHoverIcon';
import { DislikeFillIcon } from './DislikeFillIcon';
import { DislikeOutlineIcon } from './DislikeOutlineIcon';
import { LikeFillIcon } from './LikeFillIcon';
import { LikeOutlineIcon } from './LikeOutlineIcon';
import { SidebarMaxHoverIcon } from './SidebarMaxHoverIcon';
import { SidebarMaxIcon } from './SidebarMaxIcon';
import { SidebarMinHoverIcon } from './SidebarMinHoverIcon';
import { SidebarMinIcon } from './SidebarMinIcon';
import { Thinking1Icon } from './Thinking1Icon';
import { Thinking2Icon } from './Thinking2Icon';
import { ValidataIcon } from './ValidataIcon';
import { TriangleErrorDefaultIcon } from './TriangleErrorDefaultIcon';
import { TriangleErrorOutlineIcon } from './TriangleErrorOutlineIcon';
import { WarningFillIcon } from './WarningFillIcon';
import { WarningOutlineIcon } from './WarningOutlineIcon';

export default {
  title: 'Foundations/Icons',
  parameters: {
    docs: {
      description: {
        component: 'Collection of all available icons in the project.',
      },
    },
  },
  argTypes: {
    color: {
      control: { type: 'color' },
      description: 'Color of the icon',
      defaultValue: '#000000',
    },
    size: {
      control: { type: 'range', min: 16, max: 64, step: 4 },
      description: 'Size of the icon',
      defaultValue: 32,
    },
  },
};

// Map of all available icons
const iconMap = {
  AiIcon: AiIcon,
  DevIcon: DevIcon,
  ConnectionIcon: ConnectionIcon,
  Connection2Icon: Connection2Icon,
  RequirementIcon: RequirementIcon,
  EmojiIcon: EmojiIcon,
  ArtIcon: ArtIcon,
  AdjustIcon: AdjustIcon,
  BoltIcon: BoltIcon,
  ItalicIcon: ItalicIcon,
  UnderlineIcon: UnderlineIcon,
  StrikethroughIcon: StrikethroughIcon,
  RemoveFormatIcon: RemoveFormatIcon,
  AcceptIcon: AcceptIcon,
  AlertIcon: AlertIcon,
  ArrowBottomIcon: ArrowBottomIcon,
  AttachDocumentIcon: AttachDocumentIcon,
  CheckIcon: CheckIcon,
  ChevronBottomIcon: ChevronBottomIcon,
  ChevronLeftIcon: ChevronLeftIcon,
  ChevronRightIcon: ChevronRightIcon,
  ChevronTopIcon: ChevronTopIcon,
  CloseIcon: CloseIcon,
  CopyIcon: CopyIcon,
  DeclineIcon: DeclineIcon,
  DownloadIcon: DownloadIcon,
  EyeIcon: EyeIcon,
  GoogleIcon: GoogleIcon,
  LinkIcon: LinkIcon,
  LockIcon: LockIcon,
  PlusIcon: PlusIcon,
  SearchIcon: SearchIcon,
  SettingsIcon: SettingsIcon,
  UserIcon: UserIcon,
  UsersIcon: UsersIcon,
  WorldIcon: WorldIcon,
  AttachmentIcon: AttachmentIcon,
  BookIcon: BookIcon,
  ChartIcon: ChartIcon,
  Check2Icon: Check2Icon,
  ChevronSelectorVerticalIcon: ChevronSelectorVerticalIcon,
  ChipIcon: ChipIcon,
  CloudIcon: CloudIcon,
  CloudOffIcon: CloudOffIcon,
  ColorsIcon: ColorsIcon,
  DateIcon: DateIcon,
  DocumentChartIcon: DocumentChartIcon,
  DotsHorizontalIcon: DotsHorizontalIcon,
  EnterIcon: EnterIcon,
  File2Icon: File2Icon,
  File3Icon: File3Icon,
  HelpIcon: HelpIcon,
  InfoFillIcon: InfoFillIcon,
  InfoNeutralIcon: InfoNeutralIcon,
  LayersIcon: LayersIcon,
  LogoutIcon: LogoutIcon,
  MessageIcon: MessageIcon,
  PlansIcon: PlansIcon,
  PublishIcon: PublishIcon,
  RefreshIcon: RefreshIcon,
  TerminateIcon: TerminateIcon,
  UpgradeIcon: UpgradeIcon,
  UserAddIcon: UserAddIcon,
  VectorIcon: VectorIcon,
  Vector1Icon: Vector1Icon,
  Vector2Icon: Vector2Icon,
  Vector3Icon: Vector3Icon,
  Vector4Icon: Vector4Icon,
  Vector5Icon: Vector5Icon,
  Vector6Icon: Vector6Icon,
  Vector7Icon: Vector7Icon,
  Vector8Icon: Vector8Icon,
  Vector9Icon: Vector9Icon,
  Vector10Icon: Vector10Icon,
  Vector11Icon: Vector11Icon,
  EnterReverseIcon: EnterReverseIcon,
  EyeHiddenIcon: EyeHiddenIcon,
  Link2Icon: Link2Icon,
  Link3Icon: Link3Icon,
  ResizeInputIcon: ResizeInputIcon,
  TimeRefreshIcon: TimeRefreshIcon,
  Vector20Icon: Vector20Icon,
  Vector21Icon: Vector21Icon,
  Vector22Icon: Vector22Icon,
  Vector23Icon: Vector23Icon,
  Vector24Icon: Vector24Icon,
  Vector25Icon: Vector25Icon,
  Vector26Icon: Vector26Icon,
  Vector27Icon: Vector27Icon,
  Vector28Icon: Vector28Icon,
  CameraIcon: CameraIcon,
  TranslateIcon: TranslateIcon,
  Vector31Icon: Vector31Icon,
  Vector32Icon: Vector32Icon,
  LoadingBlueIcon: LoadingBlueIcon,
  LoadingDarkIcon: LoadingDarkIcon,
  LoadingLightIcon: LoadingLightIcon,
  ChatMaxHoverIcon: ChatMaxHoverIcon,
  ChatMaxIcon: ChatMaxIcon,
  ChatMinIcon: ChatMinIcon,
  ChatMinHoverIcon: ChatMinHoverIcon,
  DislikeFillIcon: DislikeFillIcon,
  DislikeOutlineIcon: DislikeOutlineIcon,
  LikeFillIcon: LikeFillIcon,
  LikeOutlineIcon: LikeOutlineIcon,
  SidebarMaxHoverIcon: SidebarMaxHoverIcon,
  SidebarMaxIcon: SidebarMaxIcon,
  SidebarMinHoverIcon: SidebarMinHoverIcon,
  SidebarMinIcon: SidebarMinIcon,
  Thinking1Icon: Thinking1Icon,
  Thinking2Icon: Thinking2Icon,
  ValidataIcon: ValidataIcon,
  TriangleErrorDefaultIcon: TriangleErrorDefaultIcon,
  TriangleErrorOutlineIcon: TriangleErrorOutlineIcon,
  WarningFillIcon: WarningFillIcon,
  WarningOutlineIcon: WarningOutlineIcon
} as const;

export const AllIcons = ({ color = '#000000', size = 32 }: { color?: string; size?: number }) => (
  <div style={{ 
    display: 'grid', 
    gridTemplateColumns: 'repeat(auto-fill, minmax(120px, 1fr))', 
    gap: '24px',
    padding: '16px'
  }}>
    {Object.entries(iconMap).map(([name, IconComponent]) => (
      <div 
        key={name} 
        style={{ 
          display: 'flex',
          flexDirection: 'column',
          alignItems: 'center',
          padding: '16px',
          border: '1px solid #e1e5e9',
          borderRadius: '8px',
          backgroundColor: '#ffffff'
        }}
      >
        <div style={{ 
          marginBottom: '8px',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          width: '48px',
          height: '48px'
        }}>
          <IconComponent 
            width={size} 
            height={size} 
            color={color}
          />
        </div>
        <div style={{ 
          fontSize: '12px',
          fontWeight: '500',
          textAlign: 'center',
          color: '#374151'
        }}>
          {name}
        </div>
      </div>
    ))}
  </div>
);

// Set default args for the AllIcons story
AllIcons.args = {
  color: '#000000',
  size: 32,
};

// Individual icon stories for testing
export const DevIconStory = ({ color = '#000000', size = 32 }: { color?: string; size?: number }) => (
  <div style={{ padding: '20px' }}>
    <h3>DevIcon with Color Control</h3>
    <div style={{ display: 'flex', gap: '16px', alignItems: 'center', marginTop: '16px' }}>
      <DevIcon width={16} height={16} color={color} />
      <DevIcon width={24} height={24} color={color} />
      <DevIcon width={size} height={size} color={color} />
      <DevIcon width={48} height={48} color={color} />
    </div>
  </div>
);

export const ConnectionIconStory = ({ color = '#000000', size = 32 }: { color?: string; size?: number }) => (
  <div style={{ padding: '20px' }}>
    <h3>ConnectionIcon with Color Control</h3>
    <div style={{ display: 'flex', gap: '16px', alignItems: 'center', marginTop: '16px' }}>
      <ConnectionIcon width={16} height={16} color={color} />
      <ConnectionIcon width={24} height={24} color={color} />
      <ConnectionIcon width={size} height={size} color={color} />
      <ConnectionIcon width={48} height={48} color={color} />
    </div>
  </div>
);

export const EmojiIconStory = ({ color = '#000000', size = 32 }: { color?: string; size?: number }) => (
  <div style={{ padding: '20px' }}>
    <h3>EmojiIcon with Color Control</h3>
    <div style={{ display: 'flex', gap: '16px', alignItems: 'center', marginTop: '16px' }}>
      <EmojiIcon width={16} height={16} color={color} />
      <EmojiIcon width={24} height={24} color={color} />
      <EmojiIcon width={size} height={size} color={color} />
      <EmojiIcon width={48} height={48} color={color} />
    </div>
  </div>
);

// Set default args for individual stories
DevIconStory.args = {
  color: '#000000',
  size: 32,
};

ConnectionIconStory.args = {
  color: '#3b82f6',
  size: 32,
};

EmojiIconStory.args = {
  color: '#f59e0b',
  size: 32,
};

// Story names for better display
DevIconStory.storyName = 'Dev Icon';
ConnectionIconStory.storyName = 'Connection Icon';
EmojiIconStory.storyName = 'Emoji Icon';
