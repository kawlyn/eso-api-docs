+++
title = "GetSubclassingAccessLevel"
api_version = "101051"
category = "General"
+++

# GetSubclassingAccessLevel

Checks the player's access level to subclassing, specifically determining if conditional access is granted during a skill respec interaction.

## Signature

```lua
GetSubclassingAccessLevel()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| accessLevel | SubclassingAccessLevel | The current subclassing access level of the player. |

## Example

```lua
if GetSubclassingAccessLevel() == SUBCLASSING_ACCESS_LEVEL_CONDITIONAL then
    self.hasConditionalAccessToSubclassing = true
end
