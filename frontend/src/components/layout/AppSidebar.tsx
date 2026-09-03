import { ExpandMore } from "@mui/icons-material";
import { List, ListItemButton, ListItemText, Box, Accordion, AccordionSummary, AccordionDetails, Typography } from "@mui/material";
import { useNavigate } from "react-router";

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
                width: "20%",
                minHeight: "calc(100vh - 64px)",
                borderRight: "1px solid #ddd",
            }}
        >
            <List>
                <SublistItem label="Dashboard" endpoint="/" />
            </List>
            <Sublist header="Branches">
                <SublistItem label="List" endpoint="/branches" />
                <SublistItem label="Detail" endpoint="/branches/detail" />
            </Sublist>
            <Sublist header="ATMs">
                <SublistItem label="List" endpoint="/atms" />
                <SublistItem label="Detail" endpoint="/atms/detail" />
            </Sublist>

            <Sublist header="Technicians">
                <SublistItem label="List" endpoint="/technicians" />
                <SublistItem label="Detail" endpoint="/technicians/detail" />
            </Sublist>
            <Sublist header="Service Calls">
                <SublistItem label="List" endpoint="/service-calls" />
                <SublistItem label="Detail" endpoint="/service-calls/detail" />
            </Sublist>
            <Sublist header="Diagnostic Reports">
                <SublistItem label="List" endpoint="/diagnostic-reports" />
                <SublistItem label="Detail" endpoint="/diagnostic-reports/detail" />
            </Sublist>
        </Box>
    </>
}

export default AppSidebar