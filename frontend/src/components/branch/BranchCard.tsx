
import {Card, Typography } from '@mui/material'

function BranchCard({ branch }: any) {
    return (
        <Card>
            <Typography>
                {branch.name}
            </Typography>
            <Typography>
                {`Branch Region: ${branch.region}`}
            </Typography>
        </Card>
    )
}

export default BranchCard
