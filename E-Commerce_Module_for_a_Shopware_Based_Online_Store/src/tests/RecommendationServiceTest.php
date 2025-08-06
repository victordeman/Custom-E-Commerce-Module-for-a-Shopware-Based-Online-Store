<?php
namespace App\Tests;

use App\Service\RecommendationService;
use PHPUnit\Framework\TestCase;

class RecommendationServiceTest extends TestCase
{
    public function testGenerateRecommendations()
    {
        $service = new RecommendationService();
        $recommendations = $service->generateRecommendations(1);
        $this->assertIsArray($recommendations);
        // TODO: Add more test cases
    }
}
