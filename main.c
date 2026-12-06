
#include <stdio.h>
#include "risk_analysis.h"

#define MAX 100

struct Pothole
{
    int id;
    char road[100];

    float length;
    float width;
    float depth;

    int traffic;
    int importance;
};

int main()
{
    struct Pothole p[MAX];
    int n, i, risk;

    printf("\n====================================");
    printf("\n SMART POTHOLE DETECTION SYSTEM");
    printf("\n====================================");

    printf("\nEnter number of potholes: ");
    scanf("%d", &n);

    if(n <= 0 || n > MAX)
    {
        printf("\nInvalid number of records!");
        return 0;
    }

    // INPUT POTHOLE DETAILS

    for(i = 0; i < n; i++)
    {
        p[i].id = i + 1;

        printf("\n\n--- POTHOLE RECORD %d ---", i + 1);

        printf("\nEnter road name: ");
        scanf(" %99[^\n]", p[i].road);

        printf("Enter length (cm): ");
        scanf("%f", &p[i].length);

        printf("Enter width (cm): ");
        scanf("%f", &p[i].width);

        printf("Enter depth (cm): ");
        scanf("%f", &p[i].depth);

        printf("Traffic (1=Low, 2=Medium, 3=High): ");
        scanf("%d", &p[i].traffic);

        printf("Road importance (1=Local, 2=Main, 3=Highway): ");
        scanf("%d", &p[i].importance);
    }

    // DISPLAY REGISTERED RECORDS

    printf("\n\n========== REGISTERED RECORDS ==========");

    for(i = 0; i < n; i++)
    {
        printf("\n\nPothole ID: P%03d", p[i].id);
        printf("\nRoad: %s", p[i].road);

        printf("\nDimensions: %.2f x %.2f x %.2f cm",
               p[i].length, p[i].width, p[i].depth);

        printf("\nTraffic Level: %d", p[i].traffic);
        printf("\nRoad Importance: %d", p[i].importance);

        risk = calculateRisk(
            p[i].length,
            p[i].width,
            p[i].depth
        );

        if(risk == 3)
        {
            printf("\nRisk Level: HIGH");
        }
        else if(risk == 2)
        {
            printf("\nRisk Level: MEDIUM");
        }
        else
        {
            printf("\nRisk Level: LOW");
        }
    }

    return 0;
}
