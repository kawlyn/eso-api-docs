+++
title = "GetAchievementIdFromLink"
api_version = "101051"
category = "General"
+++

# GetAchievementIdFromLink

Parses an achievement link string to retrieve the associated achievement ID.

## Signature

```lua
GetAchievementIdFromLink(*string* _link_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The achievement link string to parse. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The achievement ID associated with the link, or 0 if the link is invalid. |

## Example

```lua
local achievementId = GetAchievementIdFromLink(link)
if achievementId > 0 then
    print("Achievement ID: " .. achievementId)
end
