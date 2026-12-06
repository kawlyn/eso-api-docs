+++
title = "DoesPlatformSupportDisablingShareFeatures"
api_version = "101051"
category = "General"
+++

# DoesPlatformSupportDisablingShareFeatures

Checks if the current platform supports disabling share features.

## Signature

```lua
DoesPlatformSupportDisablingShareFeatures()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canDisableShareFeatures | bool | Indicates whether the platform supports disabling share features. |

## Example

```lua
if DoesPlatformSupportDisablingShareFeatures() then
    EnableShareFeatures()
end
