+++
title = "GetAchievementItemLink"
api_version = "101051"
category = "General"
+++

# GetAchievementItemLink

Returns the item link string for a specific achievement reward item based on the provided achievement ID and link style.

## Signature

```lua
GetAchievementItemLink(*integer* _achievementId_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the item link to return. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string for the achievement reward. |

## Example

```lua
local link = GetAchievementItemLink(achievementId, LINK_STYLE_SHORT)
