import { Button } from "../Button/Button";
import "./integration.scss"


interface IntegrationProps {
    integrationIcon: React.ReactNode;
    integrationName: string;
    integrationDescription: string;
    onClick: () => void;
}

const Integration = (
    {
        integrationIcon,
        integrationName,
        integrationDescription,
        onClick,
    }: IntegrationProps
) => {
    return (
        <div className="integration p-3 relative">
            <div className="integration-header flex items-center justify-between">
                <div className="integration-icon">
                    {integrationIcon}
                </div>
                <Button variant="secondary-outline" size="xs">Connect</Button>

            </div>
            <div className="integration-name mt-3">
                {integrationName}
            </div>
            <div className="integration-description mt-1">{integrationDescription}</div>
        </div>
    )
}

export { Integration };