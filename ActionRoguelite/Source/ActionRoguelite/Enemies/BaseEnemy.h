// Copyright 2024, MyCompany, All rights reserved.

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Character.h"
#include "BaseEnemy.generated.h"

class UCombatComponent;

UCLASS()
class ACTIONROGUELITE_API ABaseEnemy : public ACharacter
{
    GENERATED_BODY()

public:
    // Sets default values for this character's properties
    ABaseEnemy();

protected:
    // Called when the game starts or when spawned
    virtual void BeginPlay() override;

public:
    // Called every frame
    virtual void Tick(float DeltaTime) override;

    // --- Public Properties ---

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "Combat")
    UCombatComponent* CombatComponent;

    UPROPERTY(EditDefaultsOnly, BlueprintReadOnly, Category = "Attributes")
    float MaxHealth;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "Attributes")
    float CurrentHealth;

    /**
     * @brief Reduces the enemy's health by a given amount.
     * @param DamageAmount The amount of damage to apply.
     */
    UFUNCTION(BlueprintCallable, Category = "Attributes")
    void TakeDamage(float DamageAmount);

protected:
    // --- AI Behavior ---

    /**
     * @brief The core function for the enemy's behavior (e.g., chasing, attacking).
     * This will be driven by an AI Controller and Behavior Tree.
     */
    virtual void UpdateAI();

    /**
     * @brief Telegraphs an upcoming attack to the player.
     * This could involve playing an animation or spawning a visual indicator.
     */
    UFUNCTION(BlueprintImplementableEvent, Category = "AI|Combat")
    void TelegraphAttack();
};
