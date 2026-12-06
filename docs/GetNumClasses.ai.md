+++
title = "GetNumClasses"
api_version = "101051"
category = "General"
+++

# GetNumClasses

Returns the total number of playable classes in the game.

## Signature

```lua
GetNumClasses()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| classCount | integer | The total number of playable classes. |

## Example

```lua
for i = 1, GetNumClasses() do
    local classId, _, _, _, _, _, keyboardIcon, gamepadIcon = GetClassInfo(i)
end
