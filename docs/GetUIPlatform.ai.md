+++
title = "GetUIPlatform"
api_version = "101051"
category = "General"
+++

# GetUIPlatform

Returns the current UI platform of the game client.

## Signature

```lua
GetUIPlatform()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| platform | UIPlatform | The current UI platform of the game client. |

## Example

```lua
if GetUIPlatform() == UI_PLATFORM_XBOX then
    print("Running on Xbox platform")
end
