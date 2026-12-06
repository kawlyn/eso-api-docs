+++
title = "SetGuildFinderFocusSearchFilter"
api_version = "101051"
category = "Guilds"
+++

# SetGuildFinderFocusSearchFilter

Sets the focus search filter for the guild finder.

## Signature

```lua
SetGuildFinderFocusSearchFilter([GuildFocusAttributeValue|#GuildFocusAttributeValue] focus)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| focus | [GuildFocusAttributeValue|#GuildFocusAttributeValue] | The focus attribute value to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGuildFinderFocusSearchFilter(self.focusType)
