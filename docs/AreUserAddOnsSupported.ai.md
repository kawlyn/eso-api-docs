+++
title = "AreUserAddOnsSupported"
api_version = "101051"
category = "General"
+++

# AreUserAddOnsSupported

Returns whether the game client allows user add-ons.

## Signature

```lua
AreUserAddOnsSupported()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None |  |  |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| areUserAddOnsSupported | bool | True if user add-ons are supported, false otherwise. |

## Example

```lua
local enabled = AreUserAddOnsSupported()
if enabled then
    d("User add-ons are supported.")
else
    d("User add-ons are not supported.")
end
