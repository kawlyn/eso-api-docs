+++
title = "GetLargeAvARankIcon"
api_version = "101051"
category = "General"
+++

# GetLargeAvARankIcon

Returns the texture name for the large Alliance War rank icon corresponding to the provided rank.

## Signature

```lua
GetLargeAvARankIcon(*integer* _rank_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | integer | The rank to retrieve the icon for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| largeRankIcon | textureName | The texture name for the large Alliance War rank icon. |

## Example

```lua
self.icon:SetTexture(GetLargeAvARankIcon(rank))
