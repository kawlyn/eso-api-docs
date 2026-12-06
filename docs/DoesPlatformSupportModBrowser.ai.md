+++
title = "DoesPlatformSupportModBrowser"
api_version = "101051"
category = "General"
+++

# DoesPlatformSupportModBrowser

Checks if the current platform supports the mod browser.

## Signature

```lua
DoesPlatformSupportModBrowser()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| usesMods | bool | Returns true if the platform supports the mod browser, false otherwise. |

## Example

```lua
if DoesPlatformSupportModBrowser() then
    -- Logic to show mod browser footer
end
