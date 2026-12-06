+++
title = "GetTotalUserAddOnMemoryPoolCapacityMB"
api_version = "101051"
category = "General"
+++

# GetTotalUserAddOnMemoryPoolCapacityMB

Returns the total capacity of the memory pool allocated for user add-ons in megabytes.

## Signature

```lua
GetTotalUserAddOnMemoryPoolCapacityMB()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| totalUserAddOnMemoryPoolCapacityMB | number | The total capacity of the memory pool allocated for user add-ons in megabytes. |

## Example

```lua
local addonMemoryLimitMB = GetTotalUserAddOnMemoryPoolCapacityMB()
