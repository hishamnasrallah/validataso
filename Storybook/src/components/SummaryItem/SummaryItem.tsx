interface SummaryItemProps {

    active: boolean;
    color: string;
    count: number;
    maxNumber: number;
}

const SummaryItem = (
    {
        active,
        color,
        count,
        maxNumber,
    }
    : SummaryItemProps) => {
    return (
        <div>
            <div>
                {count} / {maxNumber}
            </div>
        </div>
    )
}