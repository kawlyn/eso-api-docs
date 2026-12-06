+++
title = "GetTotalUserAddOnMemoryPoolUsageMB"
api_version = "101051"
category = "General"
+++

# GetTotalUserAddOnMemoryPoolUsageMB

Returns the total memory usage (in megabytes) of the user add-on memory pool.

## Signature

```lua
GetTotalUserAddOnMemoryPoolUsageMB()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| totalUserAddOnMemoryPoolCapacityMB | number | The total memory usage (in megabytes) of the user add-on memory pool. |

## Example

```lua
local usageMB = GetTotalUserAddOnMemoryPoolUsageMB()
