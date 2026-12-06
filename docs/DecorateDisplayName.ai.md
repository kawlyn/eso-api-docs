+++
title = "DecorateDisplayName"
api_version = "101051"
category = "General"
+++

# DecorateDisplayName

Adds platform-specific decorations, such as platform icons, to a display name string.

## Signature

```lua
DecorateDisplayName(string displayName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name to decorate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| decoratedDisplayName | string | The decorated display name string. |

## Example

```lua
local decoratedName = DecorateDisplayName("PlayerName")
