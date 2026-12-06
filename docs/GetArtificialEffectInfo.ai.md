+++
title = "GetArtificialEffectInfo"
api_version = "101051"
category = "General"
+++

# GetArtificialEffectInfo

Returns information about an artificial effect, such as a buff or debuff, including its display name, icon, type, sort order, and timestamps.

## Signature

```lua
GetArtificialEffectInfo(*integer* _artificialEffectId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| artificialEffectId | integer | The ID of the artificial effect to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The localized name of the effect. |
| icon | textureName | The file path of the effect's icon. |
| effectType | [BuffEffectType|#BuffEffectType] | The type of the effect. |
| sortOrder | integer | The sort order of the effect. |
| timeStartedS | number | The start time of the effect in seconds. |
| timeEndingS | number | The end time of the effect in seconds. |

## Example

```lua
for effectId in ZO_GetNextActiveArtificialEffectIdIter do
    local displayName, iconFile, effectType, sortOrder, timeStarted, timeEnding = GetArtificialEffectInfo(effectId)
    local duration = timeEnding - timeStarted
    local permanent = duration == 0
end
