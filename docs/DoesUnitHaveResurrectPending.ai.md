+++
title = "DoesUnitHaveResurrectPending"
api_version = "101051"
category = "General"
+++

# DoesUnitHaveResurrectPending

Checks if a specific unit has a resurrection pending.

## Signature

```lua
DoesUnitHaveResurrectPending(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check for a pending resurrection. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasResurrectPending | bool | True if the unit has a resurrection pending, false otherwise. |

## Example

```lua
local hasResurrectPending = DoesUnitHaveResurrectPending("player")
