+++
title = "GetCollectiblePersonalityOverridenEmoteDisplayNames"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectiblePersonalityOverridenEmoteDisplayNames

Returns a table of strings containing the display names of personality-overridden emotes for a specific collectible.

## Signature

```lua
GetCollectiblePersonalityOverridenEmoteDisplayNames(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| overriddenEmoteDisplayName | string | The display name of the overridden emote. |

## Example

```lua
local collectibleId = 12345
local emoteOverrideNames = {GetCollectiblePersonalityOverridenEmoteDisplayNames(collectibleId)}
