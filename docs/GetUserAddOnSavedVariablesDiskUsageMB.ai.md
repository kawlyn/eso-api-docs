+++
title = "GetUserAddOnSavedVariablesDiskUsageMB"
api_version = "101051"
category = "General"
+++

# GetUserAddOnSavedVariablesDiskUsageMB

Returns the disk usage in megabytes for the saved variables of the specified addon.

## Signature

```lua
GetUserAddOnSavedVariablesDiskUsageMB(luaindex addOnIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| addOnIndex | luaindex | The index of the addon. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| userAddOnSavedVariablesDiskUsageMB | number | The disk usage in megabytes. |

## Example

```lua
local savedVariableUsage = AddOnManager:GetUserAddOnSavedVariablesDiskUsageMB(addOnIndex)
