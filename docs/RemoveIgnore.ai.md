+++
title = "RemoveIgnore"
api_version = "101051"
category = "General"
+++

# RemoveIgnore

Removes a player from the ignore list using their display name.

## Signature

```lua
RemoveIgnore(string displayName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the player to remove from the ignore list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local data = ZO_ScrollList_GetData(self.mouseOverRow)
RemoveIgnore(data.displayName)
