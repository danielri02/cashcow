import { ExpandMore } from "@mui/icons-material";
import { List, ListItemButton, ListItemText, Box, Accordion, AccordionSummary, AccordionDetails, Typography } from "@mui/material";
import { useNavigate } from "react-router";
import { isAdmin, isTechnician } from "../../context/roles";

function AppSidebar() {
    const navigate = useNavigate();

    function SublistItem({ label, endpoint }: any) {
        return <>
            <ListItemButton onClick={() => navigate(endpoint)}>
                <ListItemText primary={label} />
            </ListItemButton>
        </>
    }

    function Sublist({ header, children }: any) {
        return <>
            <Accordion disableGutters square>
                <AccordionSummary expandIcon={<ExpandMore />}><Typography>{header}</Typography></AccordionSummary>
                <AccordionDetails>
                    <List disablePadding>
                        {children}
                    </List>
                </AccordionDetails>
            </Accordion>
        </>
    }

    return <>
        <Box
            sx={{
                width: "15%",
                minHeight: 500,
                flexShrink: 0,
                borderRight: "1px solid #ddd",
            }}
        >
            <List>
                <SublistItem label="Dashboard" endpoint="/" />
            </List>
            <Sublist header="Branches">
                <SublistItem label="List" endpoint="/branches" />
                {isAdmin() && <SublistItem label="Create" endpoint="/branches/create" />}
                <SublistItem label="Maintenance Flags" endpoint="/branches/maintenance-flags" />
            </Sublist>
            <Sublist header="ATMs">
                <SublistItem label="List" endpoint="/atms" />
                {isAdmin() && <SublistItem label="Create" endpoint="/atms/create" />}
                <SublistItem label="Low Cash Alerts" endpoint="/atms/low-cash-alerts" />
                <SublistItem label="Reliability Ratios" endpoint="/atms/reliability-ratios" />
            </Sublist>
            <Sublist header="Technicians">
                <SublistItem label="List" endpoint="/technicians" />
                {isAdmin() && <SublistItem label="Create" endpoint="/technicians/create" />}
                <SublistItem label="Reporting Lines" endpoint="/technicians/reporting-lines" />
            </Sublist>
            <Sublist header="Service Calls">
                <SublistItem label="List" endpoint="/service-calls" />
                {isAdmin() && <SublistItem label="Create" endpoint="/service-calls/create" />}
                <SublistItem label="Colocation Discrepancies" endpoint="/service-calls/colocation-discrepancies" />
            </Sublist>
            <Sublist header="Diagnostic Reports">
                <SublistItem label="List" endpoint="/diagnostic-reports" />
                {(isAdmin() || isTechnician()) && <SublistItem label="Create" endpoint="/diagnostic-reports/create" />}
            </Sublist>
            {isAdmin() &&
                <Sublist header="Users">
                    <SublistItem label="List" endpoint="/users" />
                    <SublistItem label="Create" endpoint="/users/create" />
                </Sublist>
            }
        </Box>
    </>
}

export default AppSidebar