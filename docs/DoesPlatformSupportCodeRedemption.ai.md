+++
title = "DoesPlatformSupportCodeRedemption"
api_version = "101051"
category = "General"
+++

# DoesPlatformSupportCodeRedemption

Checks if the current platform supports code redemption.

## Signature

```lua
DoesPlatformSupportCodeRedemption()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| supportsCodeRedemption | bool | True if the platform supports code redemption, false otherwise. |

## Example

```lua
if DoesPlatformSupportCodeRedemption() then
    print("Code redemption is supported.")
end
