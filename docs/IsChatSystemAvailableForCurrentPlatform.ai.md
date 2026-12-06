+++
title = "IsChatSystemAvailableForCurrentPlatform"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# IsChatSystemAvailableForCurrentPlatform

Checks if the chat system is available on the current platform.

## Signature

```lua
IsChatSystemAvailableForCurrentPlatform()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| enabled | bool | True if the chat system is available, false otherwise. |

## Example

```lua
if IsChatSystemAvailableForCurrentPlatform() then
    -- Add menu item to link item to chat
end
