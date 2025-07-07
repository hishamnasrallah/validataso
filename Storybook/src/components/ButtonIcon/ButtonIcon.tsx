import './buttonIcon.scss';

interface ButtonIconProps {
    icon: React.ReactNode;
    onClick: () => void;
    disabled?: boolean;
    variant?: 'primary' | 'secondary' | 'destructive';
    className?: string;
    size?: 'xs' | 'sm' | 'md';
    destructive?: boolean;
}



const ButtonIcon = ({
    icon,
    onClick,
    disabled,
    variant,
    className,
    size,
    destructive,
    ...props
} : ButtonIconProps) => {

    const sizeClasses = {
        xs: 'w-6 h-6',
        sm: 'w-8 h-8',
        md: 'w-9 h-9',
    }

    const variantClasses = {
        primary: 'bg-gray-900',
        secondary: 'bg-gray-100',
        destructive: 'bg-red-500',
    }

    return (
        <button type="button" className={`button-icon ${sizeClasses[size || 'md']} flex items-center justify-center rounded-full ${variantClasses[variant || 'primary']}`} onClick={onClick} disabled={disabled} {...props}>
            {icon}
        </button>
    )

}

export default ButtonIcon;