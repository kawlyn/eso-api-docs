+++
title = "GetTotalUnusedAddOnSavedVariablesDiskUsageMB"
api_version = "101051"
category = "General"
+++

# GetTotalUnusedAddOnSavedVariablesDiskUsageMB

Returns the total disk usage in megabytes of unused addon saved variables.

## Signature

```lua
GetTotalUnusedAddOnSavedVariablesDiskUsageMB()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| totalUnusedAddOnSavedVariablesDiskUsageMB | number | The total disk usage in megabytes of unused addon saved variables. |

## Example

```lua
local unusedSavedVariableUsage = AddOnManager:GetTotalUnusedAddOnSavedVariablesDiskUsageMB()
if unusedSavedVariableUsage > 0 then
    -- Handle unused saved variables
end
