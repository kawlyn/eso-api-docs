+++
title = "GetOwner"
api_version = "101051"
category = "General"
+++

# GetOwner

Returns the owner of the object or tooltip.

## Signature

```lua
GetOwner()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| owner | object | Returns the owner of the object or tooltip. |

## Example

```lua
local owner = ItemTooltip:GetOwner()
