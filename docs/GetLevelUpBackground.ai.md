+++
title = "GetLevelUpBackground"
api_version = "101051"
category = "General"
+++

# GetLevelUpBackground

Returns the background texture name for a specific character level.

## Signature

```lua
GetLevelUpBackground(*integer* _level_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The character level to get the background for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| background | textureName | The name of the background texture for the specified level. |

## Example

```lua
local level = 50
local levelBackground = GetLevelUpBackground(level)
-- self.artTexture:SetTexture(levelBackground)
