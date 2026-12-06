+++
title = "AreAddOnsEnabled"
api_version = "101051"
category = "General"
+++

# AreAddOnsEnabled

Checks whether add-ons are currently enabled and returns a boolean value.

## Signature

```lua
AreAddOnsEnabled()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| areAddOnsEnabled | bool | Returns `true` if add-ons are enabled, otherwise `false`. |

## Example

```lua
local isEnabled = AddOnManager:AreAddOnsEnabled()
