+++
title = "IsIgnored"
api_version = "101051"
category = "General"
+++

# IsIgnored

Checks whether a specified player is ignored.

## Signature

```lua
IsIgnored(*string* _charOrDisplayName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| charOrDisplayName | string | The display name or character name of the player to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isIgnored | bool | True if the player is ignored, false otherwise. |

## Example

```lua
if not IsIgnored(data.displayName) then
    AddIgnore(data.displayName)
end
