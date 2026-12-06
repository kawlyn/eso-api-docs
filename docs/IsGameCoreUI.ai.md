+++
title = "IsGameCoreUI"
api_version = "101051"
category = "General"
+++

# IsGameCoreUI

Checks whether the current user interface is the Game Core UI.

## Signature

```lua
IsGameCoreUI()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isGameCoreUI | bool | True if the current UI is the Game Core UI, false otherwise. |

## Example

```lua
if not IsGameCoreUI() then
    -- Logic for non-Game Core UI
end
