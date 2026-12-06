+++
title = "SetKeepUpgrade"
api_version = "101051"
category = "General"
+++

# SetKeepUpgrade

Sets the keep upgrade details for a tooltip, including level and index.

## Signature

```lua
SetKeepUpgrade(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_, *integer* _upgradeLine_, *integer* _level_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | None |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | None |
| upgradeLine | integer | None |
| level | integer | None |
| index | luaindex | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
KeepUpgradeTooltip:SetKeepUpgrade(self.keepId, self.bgQueryType, self.upgradeLine, level, index)
