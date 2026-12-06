+++
title = "IsDecoratedDisplayName"
api_version = "101051"
category = "General"
+++

# IsDecoratedDisplayName

Checks if a provided name string is a decorated display name.

## Signature

```lua
IsDecoratedDisplayName(*string* _displayName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The name to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isDecorated | bool | True if the name is decorated, false otherwise. |

## Example

```lua
if IsDecoratedDisplayName(displayOrCharacterName) then
    return ZO_LinkHandler_CreateDisplayNameLink(displayOrCharacterName)
else
    return ZO_LinkHandler_CreateCharacterLink(displayOrCharacterName)
end
